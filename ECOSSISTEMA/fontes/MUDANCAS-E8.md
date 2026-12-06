# MUDANÇAS — Editor E8 (Partes 4 e 5) — v1.2, 06/12/2026

Arquivos editados (no lugar, só acréscimos e trocas pontuais; nada apagado sem substituto):
- `capitulos/04-DEPARTAMENTOS.md` (262 → ~355 linhas)
- `capitulos/05-COLABORADORES.md` (168 → ~215 linhas)

Base: `BRIEF-V1.2.md` (DD-41..DD-47), `BRIEF-V1.1.md`, `REGRAS-PAGAMENTO-FORNECEDOR.md`, achados COB-C1..C6 com "Onde entra" em Parte 4/§4.x ou Parte 5/§5.x (230 blocos extraídos; todos lidos). **Correção do dono aplicada:** quem envia o comprovante ao fornecedor é o **Compras**, uma vez só, pelo Zapp; o Finance paga, anexa e avisa "pago". C5-E1-03 **não** aplicado.

## 1. Decisões do dono aplicadas

| DD | Onde entrou |
|---|---|
| DD-41 (carteira: ativo / ex-cliente / prospect + IPC; 20 protegidas por 6 meses; avisos 90/60/30/15; teto 100/semana; rodízio [PARCIAL] sem SDR) | 4.2 Missão e Hoje; 4.3 Regras do dono, Metas, regulamento 2025; 5.2 linhas SDR, Closer, Coordenador Comercial e nota de metas. "Carteira inativa"/"inativos" trocados em 4.2, 4.3, 5.2 (sobram só como citação do termo aposentado ou divergência histórica) |
| DD-42 (avisos Finance → Zapp) | 4.13 bloco "Avisos automáticos"; 5.11 tabela "Alertas e relatórios automáticos" |
| DD-43 (pagamento a fornecedor) | 4.6 (pagamento e comprovante, homologação, DD-48/DD-49); 4.14 (cargos com Clarkson/Danila, regras, chave PIX + videochamada, um pedido por compra, comprovante pelo Compras, Kanban ALVO, Hoje com `asaas-proxy/index.ts:732-800`); 5.1 (Diretor homologa como diretor comercial; Danila acima de R$ 5.000); 5.4 (Coordenador de Compras homologa; Analista envia comprovante); 5.6 (nova tarefa do Clarkson; Contas a Pagar); 5.8 passo 11; 5.13 reescrita das alçadas |
| DD-44 (+2%/+3% também com gravadora externa; LTP recusada) | 4.6 Quantidade a comprar e cadastro da gravadora |
| DD-45 (toda interação no Singu, para sempre) | 5.10 nova linha |
| DD-46 (Lux alimenta, Singu é dono) | 4.1 (bloco novo + Hoje); 5.2 Analista de Inteligência |
| DD-47 | Sem trecho próprio nas Partes 4/5 (o desenho está no anexo do Zapp); não repetido |
| DD-48, DD-49, DD-50, DD-51 | Citados como pendentes com a recomendação do brief: 4.6, 4.14, 5.4, 5.8 (DD-48); 4.6, 4.14 (DD-49); 4.6 (DD-50); 4.15 TI, 5.7, 5.10 (DD-51) |

## 2. Achados aplicados (por seção)

- **4.1 Inteligência de Dados:** C6-LUX, C6-A-LUX, C6-B-LUX, C6-C-LUX, C6-D-LUX, C4 C13, C6-B-06, C6-C-16, C1-A-17, C1-C-11, C5-ME-24, C6-A-01, C5-CL-08, C6-A-03, C6-D-02, C6-B-05, C6-B-08, C6-B-02, C1-C-10, C6-A-08, C6-A-11, C6-B-01.
- **4.2 SDR:** C4 C01 (tira o NÃO VERIFICADO dos 5 times), C5-CL-03, C2-29, C1-B-05, C4 C04, C4 C15, C1-C-14, C5-CL-01, C6-B-04, C6-C-02, C1-A-18, C6-C-05, C6-C-06, C5-E3-07.
- **4.3 Closer:** C5-CL-01, C4 S01, C4 C11 + C6-C-01 (regulamento 2025 e divergências), C4 C12, C1-B-05, C1-A-11, C1-C-09, C4 C02, C6-C-04, C2-20, C4 C14, C4 X01, C6-B-03.
- **4.4/4.5 Artes:** C5-E2-13, C3-E-02, C1-C-20, C6-C-07, C6-B-10, C6-C-08, C1-B-03, C2-10, C2-22, C5-CT-04, C5-E2-01.
- **4.6 Compras:** C1-A-01, C1-A-02, C1-A-04, C3-F16, C1-A-23, C3-F18, C1-C-12, C1-D-04, C2-01, C3-F01 (só as condições da gravadora), C3-F10, C3-C01, C3-C03, C3-C04, C3-C05, C3-C12, C5-M-01, C5-E1-06, C5-E1-07, C5-E1-08, C5-E1-09, C5-E1-11, C5-E1-12, C5-CT-02, C5-CT-10, C5-ME-03, C5-ME-15, C5-ME-18, C6-C-13, C3-E-06, C1-B-03, C4 F05.
- **4.7 Logística:** C1-A-05, C1-B-07, C2-11, C2-14, C3-D09, C3-F11, C3-F12, C3-F14, C3-F22, C3-D01, C3-D03, C3-D05, C3-D06, C3-D07, C3-D12, C3-D15, C5-E2-02, C5-LG-01 (corrige "Lalamove V2 [CONSTRUÍDO] exercitado com 50 pedidos de teste" → [CONSTRUÍDO, SEM TESTE]: são dados de demonstração), C5-LG-02, C5-LG-03, C5-LG-04, C5-LG-06, C5-ME-20, C6-D-15, C5-E2-01.
- **Bloco novo "SP: prédio, uniformes, câmeras e segurança" (antes da 4.8):** C1-C-01, C3-F04, C2-30, C1-B-11, C1-C-19 (sem a câmera de banheiro), C1-C-08, C5-E2-05, C5-E2-03, C5-PL-06, C1-C-05.
- **4.8/4.9:** C3-D14, C3-C01, C5-E2-03, C5-PL-06, C5-E2-06, C5-PL-03.
- **4.10 Gravação:** C1-C-02 (com a divergência 5 fiber × FB01–04 do Bitrix), C3-F07, C3-F02, C5-E2-08, C1-A-20.
- **4.11/4.12:** C5-ME-12, C1-C-03, C1-C-13, C3-F05, C2-09, C1-B-12, C3-F03, C5-E2-12, C3-D14, C3-D13.
- **4.13:** DD-42, C2-02, C6-D-10, C5-ME-13, C5-E1-20, C5-ME-08, C5-E1-22, C4 F07, C6-B-13, C5-E1-23, C1-B-07, C2-13.
- **4.14:** DD-43, C5-E1-01 e C5-PL-09 (adaptados: videochamada gravada da DD-43), C5-E1-02 (sem o teto de R$ 3.000), C5-E1-04, C5-E1-05, C4 F05, C3-F16, C2-14, C3-D09, C4 F03, C4 F04 (vale do dia 15), C1-B-07, C2-13, C5-ME-13, C2-24, C5-E1-24, C5-PL-04, C1-C-07, C5-PL-01, C5-PL-02, C1-A-03.
- **4.15:** DP — C5-CL-05, C5-ME-11, C6-D-11, C2-13, C1-A-10, C4 F04, C2-15, C5-PL-05, C1-A-27, C2-05, C5-E3-17; RH — C5-M-03, C1-D-05, C4 F07; TI — C1-B-06, C2-03, C6-A-13, C6-B-11, C5-E3-08, C5-M-05, C5-IF-10; Manutenção — C1-C-06, C1-B-16, C1-C-05, C5-PL-01; Limpeza — C1-C-15, C1-B-16, C5-E3-17, C5-PL-02; Marketing — C6-C-14, C6-B-09, C6-C-06, C1-B-08, C2-18, C1-D-02, C6-A-07, C5-GS-06; Importação — C1-B-13, C3-D15; Catálogo e Produtos (linha nova) — C5-GS-08; Diretoria — C1-B-02, C2-19; Notas — C1-B-11, C1-C-16, C6-C-11, C1-C-17, C1-A-24, C1-D-02.
- **5.1:** DD-43, C1-B-02, C2-19, C4 F04.
- **5.2:** DD-41, DD-46, C5-CL-01, C6-D-02, C6-A-03, C4 C04, C4 C15, C6-B-04, C5-E3-07, C5-E1-19, C4 C01, C5-CL-03, C4 C14, C2-19, C4 C02, C6-C-04, C2-20, C6-C-15, C2-06.
- **5.4/5.5:** DD-43, C5-E1-07, C5-E1-12, C5-ME-15, C5-M-01, C5-E1-11, C5-E2-02, C3-D09, C5-ME-20, C5-LG-04, C1-A-05, C3-D14.
- **5.6:** DD-43 (nova tarefa do Clarkson), C5-E1-05, C4 F04, C5-ME-13.
- **5.7:** C4 F04, C5-E3-05, C5-E3-17, C2-13, C1-B-06, C2-03, C5-E3-03, C5-PL-12, C6-B-11, C6-A-13, C5-E3-08, C4 F03, C5-M-05, C5-PL-05, C5-PL-01, C1-C-06, C1-B-16, C1-C-05, C1-C-15, C5-PL-02.
- **5.8:** passo 11 (DD-43 + comprovante pelo Compras); passo 17 (DD-48).
- **5.10:** C5-E2-04, C5-E3-09, C5-PL-08, DD-45, C5-E2-14, C5-E1-17, C5-E3-06, C5-PL-05, C5-E3-02, C5-PL-12, C5-E1-16, C5-E1-19, C6-B-11, C5-E3-04, C5-E1-23, C6-B-15, C2-27, C1-B-04, C1-B-10, C2-04, C1-A-21, C1-C-04.
- **5.11:** C5-E3-16, C5-E1-19, C2-10, C1-B-03, C1-A-13, C5-E2-13, C5-PL-07, C5-E1-11, C1-B-01, C2-16, C2-02 + DD-42 (tabela nova).
- **5.12:** C1-B-12, C1-A-22, C2-21.
- **5.13:** DD-43, C5-E1-02, C5-PL-09, C4 F05, C5-E1-04.

## 3. Não aplicados (e por quê)

| Achado | Motivo |
|---|---|
| C5-E1-03 (o Finance envia o comprovante ao fornecedor) | **Revogado pelo dono** (correção recebida nesta tarefa; DD-43 / REGRAS B2). Nas tarefas de Compras ficou "envia o comprovante ao fornecedor". |
| Teto de R$ 3.000 de C5-E1-02 / C5-PL-09 / FI-07 | Revogado (DD-43, REGRAS A8). O resto do achado (total da ordem, soma do dia, recusa com motivo) foi aplicado. |
| C3-F01: "na gravação externa vale o % da gravadora, se maior (LTP 15–20%)" | Contradiz a DD-44 (pedido da LTP recusado). Ficou só o resto do cadastro da gravadora. |
| C5-E3-07: parâmetros do motor (180 dias, pool frio, bloqueio 60 d, crédito 30 d, 250 por onda) | Contradizem a DD-41 (rodízio sem pool frio, teto 100/semana). Ficou só a ordem para ligar o rodízio; os parâmetros que restarem são pendência da Parte 10 (E10). |
| C4 C11: "DD novo (DD-40)" | O número DD-40 já existe com outro assunto. O 50/50 em férias/falta × plano-D39 virou "decisão pendente — ver Parte 10.2" sem número. |
| C1-C-19: câmera no acesso aos banheiros | Regra do brief: só como pendência jurídica na Parte 10 (outro editor). Na Parte 4 ficou só a frase "não entra como regra — pendência jurídica". |
| C1-C-10: perfis pessoais de funcionários de concorrentes | Proibido copiar (brief). Ficou a regra "não entram em sistema nenhum". |
| C6-B-09 / C6-C-06 / C6-C-LUX: testes de falha de segurança e leitura de pedidos de outros anunciantes no Freeshop; OSINT de pessoa | Risco jurídico; brief proíbe. Usado só o fato "a Promo anuncia no Freeshop". |
| C6-A-01: "duplicata confirmada é apagada de vez" | Contradiz a regra atual (nada se apaga); entrou só como divergência histórica. |
| C6-C-05 / C1-A-18: meta de 1.000 ligações/dia, "frete cortesia" | Só como divergência histórica (política de frete de 05/11/2026 prevalece). |
| C5-GS-12 (conteúdo do produto) | Destino real: dossiê/ficha do Gifts (R3), não Parte 4/5. |
| C5-CL-04 (ponte do ponto para o Bitrix, `gestao_time_promo`) | Destino: Parte 8.4 (outro editor). |
| C5-LG-11 (queda do WhatsApp sem ninguém notar) | Destino: ficha do Zapp e Parte 9.6 (outro editor). |
| C5-IF-02 (VPS de 1 nó, regra 17) | Destino: Parte 9.6 (outro editor). |
| C5-CL-01 (parte das cooperativas fora da hierarquia: Unimed, agro, bancos; Uniprime) | Destino: Parte 2.1 / ficha do Singu. Nas Partes 4/5 entrou só a parte de carteira. |

## 4. Para outros capítulos (anotar; não mexi)

- **Parte 3 (passos):** os textos aplicados aqui também têm destino em P-nn — C3-C12 e C5-E1-12, C5-E2-01, C5-E2-12, C5-E2-08 (§3.9); C6-D-10, C5-ME-08 (P36); C6-B-13, C5-ME-12, C6-C-04 (P44); C3-D13, C3-D14 (P37); C3-F11, C3-D03, C3-D12, C6-D-15 (P35); C5-M-01, C5-E1-06 (P22); C6-C-LUX e C6-D-LUX textos de P01/P02; C6-C-02 (P02).
- **Parte 3 / 6 — atenção:** o manual dizia "Lalamove V2 [CONSTRUÍDO] (exercitado com 50 pedidos de teste)". Pelo C5-LG-01, os 50 pedidos são dados de demonstração e nunca houve corrida real → corrigi para [CONSTRUÍDO, SEM TESTE] na 4.7; conferir a mesma frase em P26/P27 e na ficha do Lalamove.
- **Parte 6 (fichas):** C6-LUX texto 2 e C6-D-LUX (ficha do Lux); C6-D-11 (ficha do DP V3: espelho em papel × `ponto_espelhos_assinados`); C2-27 (ficha do Zapp); C2-16 (ficha do Task Gifts); C5-E3-04 (ficha do Fator X); C3-D05/C3-D06 (ficha do Lalamove).
- **Parte 2.1:** C6-LUX texto 3; C5-GS-06; C5-CT-02; C6-B-01 (base `prospeccao` da AtomicaBR como cópia fora do dono).
- **Parte 8:** C5-CL-04; C5-PL-03 (trocar "Conserto 1744 → Fast" por Estoki); C6-C-12.
- **Parte 9.6:** C5-LG-11; C5-IF-02.
- **Parte 10 (câmera de banheiro, C1-C-19):** pendência jurídica.

## 5. Pendentes novos escritos como "decisão pendente — ver Parte 10.2" (sem número; para o E10 numerar a partir de DD-52)

1. Meta do SDR e cota mensal das fontes pagas do Lux (4.1, 4.2).
2. Cotar concorrentes com nome e e-mail fictícios (4.1, C1-C-10).
3. Compras públicas/portais de compras como canal (4.1, C6-A-08).
4. Quem cuida do calendário de datas comemorativas e com que antecedência (4.2, C1-C-14).
5. 50/50 em férias e falta (regulamento 2025) × "a comissão não se divide" (plano-D39) (4.3, C4 C11/C6-C-01).
6. Premiação variável, PLR e enquadramento legal (4.3, 5.2, C2-20).
7. Gravado pelo próprio fornecedor como quinto caminho de produção (4.5, C5-CT-04).
8. Peso de cada medida na nota única do fornecedor (4.6, C5-CT-10).
9. Fornecedor entrega direto na gravadora: proibir ou permitir com fotos (4.6, C3-C12).
10. Total Express acima de 10 kg: cotar por volume ou contratar o Standard (4.7, C6-D-15).
11. Pesos da escolha de frete por envio (4.7, C3-F22).
12. Gratificação e limite de carga em ônibus/BlaBlaCar (4.7, C3-F11).
13. Saldo mínimo e gatilho de recarga das carteiras pré-pagas (4.7, C5-LG-03).
14. Quem autoriza o envio parcial: vendedor (ES-13) × Gestão Administrativa (4.12, C5-E2-12).
15. Videochamada antes das 24 h libera o pagamento? (recomendação: não) (4.14, REGRAS C3).
16. Ordens de manutenção no Finance (RN-32) × TPM do Fast (4.14, C5-PL-01).
17. Ordem de aprovação das férias (4.15, C5-CL-05).
18. Quem faz o Marketing hoje (4.15, C1-B-08/C2-18).
19. Criar a área de Importação própria (4.15, C1-B-13).
20. Estruturas previstas (Sucesso do Cliente, Feiras e Eventos, Licitações, Qualidade, plano de cargos; áreas comerciais em SP) (4.15, C1-B-11/C1-C-16).
21. Regime dos vendedores CLT → PJ (5.2, C6-C-15).
22. Valor de X por nível e tempo mínimo de casa na promoção (5.2, C2-06).
23. Prazos da v1.4 fora da régua (4 h do Executivo, 2 h da revisão do layout) (5.11, C1-A-13).

## 6. Pontos NÃO VERIFICADOS ou a conferir pelo dono

- Cargo do Clarkson: no Bitrix é "Assistente Administrativo"; a DD-43 o chama de analista financeiro. Mantive o nome e escrevi "analista financeiro na regra do dono".
- A DD-43 chama a Danila de "coordenadora financeira"; no Bitrix ela é "Diretora - Financeiro". Mantive os dois.
- Quem é o "diretor comercial" que homologa fornecedor novo: NÃO VERIFICADO (escrevi no Diretor Geral, com a ressalva).
- Se o Finance já restringe a aprovação acima de R$ 5.000 à Danila e até R$ 5.000 ao Clarkson: NÃO VERIFICADO (código não relido); marcado [PARCIAL] com base no que a 4.14 já dizia.
- Situações herdadas dos achados com NÃO VERIFICADO mantido: turnos de SP (C3-F07), horários de corte das transportadoras (C3-D12), DMARC/SPF hoje (C6-A-13), situação da empresa de SP (C1-C-17), Gestão de Goiás (C6-C-11), 2,5% de comissão hoje (C6-C-04), regras de disparo em massa (C6-A-07).
