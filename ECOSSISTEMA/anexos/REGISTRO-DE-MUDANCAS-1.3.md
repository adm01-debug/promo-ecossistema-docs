# REGISTRO DE MUDANÇAS — VERSÃO 1.3 (06/12/2026)

Versão 1.2 preservada em `versoes/MANUAL-v1.2.md`. Origem: estudo exaustivo do Bitrix24 (API + telas: 457 funis, 170 BizProc, robôs, acessos), dos 305 fluxos do n8n, análise das conversas com IA (K1–K6, FA-01..56), desenhos de tarefas/kanban/calendário, automação por etapa e gestão de acessos, plano de replicação (RB-nnn) e execução de 06/12.


---

## MUDANCAS-E11 — Bitrix24: anexo de automações e kanbans + correções da Parte 8 (06/12/2026)

Editor E11. Insumos: `validacao/BX-B1.md` (+ `BX-B1-anexo-campos.md`), `BX-B2.md`, `BX-B3.md` e as respostas cruas em `validacao/bx2/`. Decisão nova recebida durante o trabalho: **DD-88** (06/12/2026) — cada sistema terá um mini módulo de Tarefas + Kanban + Calendário, interligados e automáticos; herdeiro das tarefas avulsas, das tarefas criadas por robô e dos kanbans do Bitrix; [A CONSTRUIR] até sair o desenho de reaproveitamento do componente de kanban.

Arquivos tocados: **só** `capitulos/08-BITRIX24-DE-PARA.md` (editado) e `capitulos/anexo-BITRIX24-AUTOMACOES-E-KANBANS.md` (novo). Scripts de montagem do anexo (reproduzíveis, só leitura dos insumos): `validacao/e11/gera_areas.py`, `extrai.py`, `monta.py`.

## 1. Reconciliação pedida: de onde vêm os leads

- B1 disse "97 % dos leads novos vêm do WhatsApp do vendedor" (90 dias, desde 07/09: 1.545 de 1.588 com a origem "Marketing | Whatsapp"). B3 disse "473 de 474 leads desde 01/11 criados por ligação". Conferido em `bx2/B1/status_all.json` (lista `SOURCE`): a origem chamada "Marketing | Whatsapp" tem `STATUS_ID = CALL`, `SYSTEM = Y` — é a origem de **ligação** do Bitrix, renomeada pelo portal. A origem real do WhatsApp é `34|BITRIX_WHATCRM…` ("WHATSAPP": 1.217 leads, nenhum depois de 18/03/2026).
- Os números batem (períodos diferentes). **Verdade:** o Bitrix cria um lead a cada ligação com número que não conhece, no nome de quem ligou (desde 01/11: vendas 246, financeiro 142, logística 59, compras 20 — `bx2/B3/leads_desde_2026-11-01_contagens.json`); 89 % das ligações são de saída (1.565 de 1.768, `bx2/B3/telefonia_contagens.json`); a divisão dos leads entre ligação de entrada e de saída não foi contada (NÃO VERIFICADO). B1 leu o nome da origem; o erro dele foi corrigido no anexo (DIV-G01 reescrita) e na Parte 8.

## 2. O que mudou em `08-BITRIX24-DE-PARA.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| Abertura | "leads que entram todos os dias (~17 por dia útil)" → + "não são clientes novos: um lead por ligação de número desconhecido"; link para o anexo novo e para a 8.6 | B3 §1 item 3; reconciliação |
| Nota de fonte | "Continuam SEM PROVA os robôs de etapa… API devolve lista vazia" → robôs não saem pela API; 4 confirmados ao vivo (Lead, 1272, 1534, 1306); Orçamento segue SEM PROVA | B2 §2.1, B3 §2.4 |
| 8.1 cadeia | "Expedição Entradas 1502 →" → "(robô 1534: tarefa 'Confirmar o Recebimento')" | B2 §2.3 (achado novo) |
| 8.1 totais | "de Expedição Entradas em diante nenhum robô move o cartão" → mantido, + robô 1534 existe (7 tarefas em 14/04/2026) e BizProc 4578/4618/4762 só calculam e avisam | B2 §1 item 4 |
| 8.1 BizProc 4852 | "dá prazo de retorno ao cliente e avisa; é a mesma régua do follow-up (plano-D3)" → prazo para o orçamento **sair da fila** (4/24/48 h pela prioridade), **manual e nada o dispara**; não é follow-up; prazo de montar orçamento = pergunta ao dono | B2 §1 item 5, D-07; B1 DIV-A13 |
| 8.1 funil da gravação | + exceção Fiber Laser funil 1112 (defeito de desenho); técnicas de apoio: funil curto é só planejamento, o posto tem 11 etapas com peça piloto e registro de perdas | B1 DIV-B10, DIV-B12, RB1-B06 |
| 8.2 Lead/telefonia | + o que está vivo (telefonia cria lead; e-mail até 25/11; Canal Aberto até 18/03) e a regra do herdeiro (só entrada de número desconhecido vira lead, fila do gestor; `lead.criado` [A CONSTRUIR]; Zapp/Hello criando lead no Bitrix [DEFEITO]) | B3 §2.6, D1; B1 DIV-A10 |
| 8.2 Tarefas do Bitrix | "Task Gifts V2 (provável; NÃO VERIFICADO)" → mini módulo Tarefas + Kanban + Calendário de cada sistema (DD-88) [A CONSTRUIR]; Task Gifts não herda (TG-01) | B3 D4; DD-88 |
| 8.2 Asana/Excel | "Task Gifts V2" → mini módulo de tarefas (DD-88) | DD-88 |
| 8.2 DP/RH | "(+ Task Gifts para tarefas/indicadores)" → tarefas no mini módulo do DP V3 (DD-88); Task Gifts só gamificação | DD-88; plano 14 |
| 8.2 nova linha | Agenda de máquinas (Booking): 50 estações em 15 tipos → Fast ([CONSTRUÍDO] cadastro por técnica; [A CONSTRUIR] reserva por horário e carga das 50) | B3 §2.10, RB3-10 |
| 8.2 Conserto 1744 | já dizia Estoki (outro editor corrigiu antes) — conferido, sem mudança | B1 DIV-B07 |
| 8.2 nota de fontes | + fontes das linhas de 06/12 (anexo e DD-88) | — |
| 8.3 item 3 | "Tarefas (substituto não nomeado)" → casa decidida (DD-88) [A CONSTRUIR]; uso atual 107 tarefas desde 01/10 | B3 §2.2; DD-88 |
| 8.3 item 4 | telefonia + "está em uso hoje: 1.768 ligações, 914 gravadas" e estado no Hello [PARCIAL] com evidência (`Hello_V3/src/hooks/__tests__/useCallRecording.test.ts`, `.env.example:83-85`, conferidos em 06/12) | B3 §2.7, mapa |
| 8.3 item 6 | "Exceção: 4852 existe e está construído" → 4852 não é exceção (fila do orçamento, manual) | B2 D-07 |
| 8.4 | novo parágrafo "Chamadas do Bitrix ao n8n": 21 chamadas em 20 BizProc, sem credencial; tokens nos nós; "PIX - Validacao" UPDATE sem filtro [DEFEITO] | B3 §2.5, D2, D3 |
| 8.5 "O que ainda se mexe" | "só leads entram de verdade" → origem `CALL`, quem cria, telefonia, tarefas, robôs do Lead; e-mail/Canal Aberto parados | B3 §1, §2; reconciliação |
| 8.5 BizProc | "4852 dá o prazo de retorno" → "tem escrito o prazo da fila, manual" | B2 |
| 8.5 robôs/gatilhos | + duas respostas da API (lista vazia × Application context required) e os 4 confirmados; 1502 tem robô | B2 §2.1, B3 §2.4 |
| 8.5 conclusão | "único fluxo vivo é a entrada de leads (telefonia/e-mail)" → vivos: telefonia (com lead), tarefas avulsas, robôs do Lead; destino de cada um | B3 D5 |
| 8.5 alerta | + `voximplant.sip.get` entrega senhas SIP das 5 linhas; trocar senhas | B3 §1 item 10 |
| 8.6 (nova) | resumo do estudo + link para o anexo | pedido do coordenador |

## 3. O anexo novo `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md` (~400 KB, 2.000 linhas)

Seções: 1 resumo · 2 como ler (marcas, situação, códigos) · 3 o que está vivo (com a reconciliação) · 4 **13 áreas** (kanbans com situação e contagens, funis com cartões etapa a etapa, funis vazios com o desenho, cada BizProc e robô em 1 linha com herdeiro e chamada ao n8n) · 5 tarefas/telefonia/canais/agenda/listas/bots (herdeiro DD-88) · 6 cadeias ponta a ponta · 7 mapa de herança completo (B1 254 linhas por área, B2 38, B3 32; placar) · 8 regras escondidas (RB2-01..17, RB1-A01..A11, B01..B13, C01..C16, D01..D18, E01..E17, RB3-01..13 = 105) · 9 divergências (DIV-G, A, B, C, D, E, AU, TG ≈ 86) + 9.9 conflito, perguntas e números do código · 10 mortos · 11 segurança · 12 limites.

Cuidados aplicados: códigos de plano viraram `plano-Dnn` (nenhum "D-xx"/"Dxx" solto restou; conferido por regex); nomes de sócio em funis da SPA 1790 → "emitente A/B" e no BizProc 4760 → "emitentes A e B"; apelido de pessoa num alerta → cargo; grupo "VENDEDOR THEO" → "VENDEDOR A"; trechos de código em caminhos de webhook (funcionam como senha) → `<código>`; nenhum host, token ou senha. Pessoas só com nome + cargo (Heloisa Santos, Coord. Arte-Criação; Abner Pereira, Coord. TI/Processos; Joaquim, Diretor). Os 2.366 campos **não** foram copiados (ficam em `validacao/BX-B1-anexo-campos.md`).

Correções feitas sobre os insumos (dentro do anexo): DIV-G01 reescrita (leads de ligação, não de WhatsApp); linhas de tarefas no mapa B3, RB3-01 e DIV-TG04 atualizadas para DD-88; RB2-01 (+2 %) completada com a regra do dono de 06/12 (vidro/porcelana +3 %, O.S. lisa com quantidade vendida e liberada pela triagem, O.S. fabricada +2 %); RB2-17 e a linha do robô 1272 marcadas "teto de R$ 3.000 revogado — DD-43"; DIV-A13, DIV-B07, DIV-B10 e DIV-TG05 marcadas como corrigidas na Parte 8.

## 4. Não aplicado (e por quê)

- Tudo o que pertence a outros capítulos (seção 5 abaixo): a regra do brief é editar só o cap. 08.
- B1 RB3-09 / BizProc 4744–4746 (distribuição por filial): **não** vira regra — plano-D6/DD-06 descartaram filiais; fica só como desenho guardado (DIV-G04).
- B2 "arredondar sempre para cima" (R-01): não escrito como regra; virou pergunta 10 (o dono não decidiu).
- Contagem dos leads por tipo de ligação (entrada × saída): não feita (seria nova consulta ao Bitrix); marcada NÃO VERIFICADO.

## 5. PARA OUTROS CAPÍTULOS

Texto pronto entre aspas; o código entre parênteses aponta a regra/divergência no anexo, onde está o texto completo e a fonte (BizProc, SPA, arquivo:linha).

### Parte 3 — `03-JORNADA-DO-PEDIDO.md`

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

### Parte 4 — `04-DEPARTAMENTOS.md`

- Financeiro: contas a pagar futuras com ciclo próprio (RB1-C10); conciliação com categorias fixas (RB1-C13); créditos com fornecedor por quantidade (RB1-C09); quem autoriza pagamento = DD-43 (o teto de R$ 3.000 do robô 1272 está revogado).
- "Só Compras e Logística pedem pagamento": o Bitrix tinha a SPA 2068 do DP e a 1226 da Logística → incluir a Logística (já prevista) e o DP **se o dono confirmar** (pergunta 12; DIV-G08, DIV-E04).
- DP: hora extra 55 % no Bitrix × 50 % fixo no DP V3 (pergunta 8); verbas da folha (RB1-E02); situação do vale e prova de pagamento (RB1-E03); empréstimo com 3 autorizações (RB1-E04); VT por PIX por centro de custo e Matriz × Filial (RB1-E05); exame admissional e passos da contabilidade (RB1-E06); Fase 4 pede TI, ponto e estoque (RB1-E07); EPI por cargo (RB1-E08); fluxo do atestado (RB1-E09); desligamento começa por triagem (RB1-E13); compras do DP com retirada no estoque (RB1-E16); processos de aprovação de RH do Bitrix (RB3-12). Férias: falta o 3º nível (diretor) no DP V3 (`DP:src/hooks/useFeriasAprovacao.ts:18-45`; DIV-E01).
- RH: recrutamento detalhado (RB1-E10), PDI de liderança (RB1-E14), 11 trilhas de onboarding (RB1-E15). TI: auditoria por tipo (RB1-E17).
- Logística §4.7: corrigir "Lalamove V2 [CONSTRUÍDO, SEM TESTE]" → [CONSTRUÍDO] na corrida automática (DIV-D11); transportadora nasce `homologada DEFAULT TRUE` no Loggi contra a regra de validação (DIV-D04); corridas mínimas 70/100/50 (pergunta 6); formato do endereço (pergunta 7).
- Gravação: RN-12 (piloto só se o cliente pedir) está **superada** pela DD-39 — o desenho do Bitrix já tinha a etapa em todo posto (DIV-G06).
- Em todos os departamentos: tarefas e kanban de time = mini módulo de tarefas do sistema do departamento (DD-88).

### Parte 5 — `05-COLABORADORES.md`

- Tipos de contrato (Autônomo, CLT efetivo, Estágio, Jovem aprendiz, PJ, Temporário, Trainee, CLT intermitente; jornada diurna ou noturna; Júnior/Pleno/Sênior) (RB1-E12); proposta com remuneração variável (RB1-E11; pergunta 13).
- Rotina de cada cargo: "as tarefas que hoje o Diretor e as coordenações delegam pelo Bitrix (107 de 01/10 a 05/12) passam a chegar no kanban de tarefas do sistema do cargo, criadas automaticamente pelo evento anterior (DD-88)". Ex.: Analista Financeiro recebe "pagar" quando o Compras compra; Coord. Arte-Criação recebe o mockup por item e o alerta de arte parada.

### Parte 6 — `A-CATALOGO-DE-SISTEMAS.md`

- Em **cada** sistema do pedido (Champions, Gifts, Design, Supply, Fast, Estoki, Loggi, Lalamove, Finance, Singu, DP V3): "mini módulo de Tarefas + Kanban + Calendário, ligado aos dos outros sistemas por eventos (DD-88) — [A CONSTRUIR]".
- **Task Gifts V2:** "gamificação (catálogo, XP, desafios); não é sistema de tarefas (plano 14, TG-01; DD-88)".
- **Hello V3:** herda a telefonia viva do Bitrix (5 linhas Fale Fácil, 1.768 ligações desde 01/11, 914 gravadas) — [PARCIAL]; ainda tem código que cria lead no Bitrix [DEFEITO] (`HE:supabase/functions/bitrix-api/index.ts:138`).
- **Fast:** herda a agenda de 50 máquinas; falta reserva por horário (RB3-10).
- Pontes que ainda escrevem no Bitrix (para a ficha de cada um): Finance (`bitrix24-sync`, `enviar-bitrix24-tributario`, `log-sped-bitrix24`, `sincronizar-anomalia-bitrix24`, `sync-profile-to-bitrix` — DIV-C11), Loggi e Lalamove (DIV-D10), DP (`sincronizar-bitrix`, DIV-E07), Zapp (`bitrix-api` cria lead, DIV-A10).

### Parte 7 — `B-MATRIZ-DE-INTEGRACOES.md`

- Hello → Singu/Champions: `lead.criado` só para ligação de entrada de número desconhecido [A CONSTRUIR]; Zapp/Hello → Bitrix (`crm.lead.add`) [DEFEITO] a desligar.
- Bitrix → n8n: 21 chamadas em 20 BizProc, sem credencial; padrão do dono = assinatura `x-webhook-signature` + `x-timestamp` (README §5.3); "PIX - Validacao" UPDATE sem filtro [DEFEITO]; "Buscar Fornecedores Compras Gravação" grava na SPA errada (DIV-TG06).
- Eventos que criam tarefa no sistema seguinte (DD-88): ex. `compra.emitida` (Supply) → tarefa "pagar" (Finance); arte pedida (Champions/Gifts) → mockup por item (Design); material enviado → "confirmar recebimento" (Estoki).
- Champions → Supply: o pacote por item vai sem valor, prazo, técnica e grupo [DEFEITO] (mapa 7.2, Item 2054); Supply apaga o grupo de produção na entrada (DIV-C03); Design → Fast funde técnicas e manda prioridade fixa "alta" (DIV-B02, DIV-B03).
- Supply aprova e marca pago (`SUP:src/hooks/usePagamentos.ts:221-239`) e o Finance tem tela de pedido de compra (DIV-C01, DIV-C02) — contra DD-10/DD-43.

### Parte 8-B — `08b-N8N-AUTOMACOES.md` (não está na lista do pedido, mas é onde o fluxo mora)

- Lista dos fluxos chamados pelo Bitrix com o casamento (12 confirmados, 7 só pelo nome, 1 não encontrado) — anexo 5.5; defeitos "PIX - Validacao" (3 UPDATE sem filtro) e "Limpa Campo" na SPA 2018.

### Parte 2 — `02-FONTES-DA-VERDADE.md` (achado do B1)

- Linha 45: endereços de entrega do fornecedor incluem gravadoras parceiras → trocar por "gravadora só com aval do Coordenador de Compras (DD-62)" (DIV-C09).

### Parte 9 — `09-ESTADO-REAL-E-PLANO.md`

- Antes de desligar o Bitrix: (1) telefonia → Hello (as 5 linhas, plano-D29) com o filtro de lead; (2) tarefas avulsas → mini módulo de tarefas (DD-88, nova frente [A CONSTRUIR]: desenho de reaproveitamento do componente de kanban); (3) desligar Zapp/Hello criando lead no Bitrix.
- Segurança já: fechar o MCP do Bitrix sem credencial e trocar as senhas SIP das 5 linhas na Fale Fácil; corrigir o "PIX - Validacao"; pôr assinatura nos webhooks do n8n.
- Placar de herança do Bitrix (para o painel): 254 linhas — 31/7/118/65/33; 38 regras de BizProc — 9/4/10/13/0 (+2 não verificadas).

### Parte 10 — `10-DECISOES-E-GLOSSARIO.md`

- **Registrar DD-88** (decidida em 06/12/2026) se ainda não estiver: "Cada sistema terá um mini módulo de Tarefas + Kanban + Calendário, interligados e automáticos; um evento num sistema cria a tarefa do próximo colaborador/time; reaproveita o código de kanban existente (componente único, sem pagar duas vezes). Herda as tarefas avulsas, as tarefas de robô e os kanbans do Bitrix. Estado: [A CONSTRUIR]."
- **CONFLITO NAS DECISÕES DO DONO:** RN-18 (vendedor escolhe o modo fiscal, sem padrão) × plano-D16 (vazio = remessa + venda após a entrega). O Bitrix (BizProc 4760) fixava a natureza por emitente × UF.
- **RN-12 superada pela DD-39** (marcar no glossário/regras).
- **Perguntas ao dono (10.2; o E10 numera):**
  1. Existe prazo para **montar** o orçamento? (4852: 4/24/48 h pela prioridade, escrito e desligado) — recomendação: sim.
  2. Conversa que chega no **WhatsApp do próprio vendedor**: é dele ou vai à fila do gestor (RN-06)? — recomendação: cliente da carteira fica com ele; número desconhecido vai à fila.
  3. **4 emitentes × 3 empresas** (DD-17): SPA 1790 tem Brasil Marcas Matriz, Filial, emitente A e emitente B — confirmar razão social e UF.
  4. **Dono do box de saída:** Estoki (manual, plano-D5) × Loggi (16 boxes no código) — recomendação: Estoki.
  5. **Corridas mínimas do motorista Lalamove sem aprovação:** manual 70 × Bitrix 100 × código 50.
  6. **Formato do endereço do estoque:** PP-01..03 × S-01..10 × andar 1–4 (Bitrix) × R1-M12-C (manual).
  7. **Hora extra 55 % (Bitrix) × 50 % (DP V3)** — é da convenção?
  8. **Arredondamento do +2 %/+3 %** — recomendação: para cima, peça inteira.
  9. **Temperatura do cliente**: escolhida pelo vendedor × calculada — recomendação: o vendedor marca.
  10. **DP pode pedir pagamento** ao Finance (VT, exame, empréstimo)?
  11. **Remuneração variável de cargos não comerciais** (Task Gifts × Champions).
  12. **Limpeza tem sistema?** (checklist no DP V3 ou fora).
  13. **Triagem opcional** só para suprimento/estoque liso?
  - ~~Onde ficam as tarefas avulsas~~ — **respondida pela DD-88**, não perguntar.
- **Números do código que contradizem o dono** (vale o dono; para a 10 e para a Parte 9 como correção):
  - Vale: **40 %** no DP V3 × **30 %** RN-15 (`DP:supabase/functions/adiantamento-salarial/index.ts:94`).
  - Desconto sem aprovação: **5 %** no Gifts × **15 %** RN-04 (`GI:supabase/migrations/20260414193435_871210cd-f0d8-40ee-ae9f-401b4887727f.sql:6`).
  - SLA de lead: **8 h** no Champions × **1 h** RN-16 (`CH:supabase/functions/check-lead-sla/index.ts:91`; `CH:supabase/migrations/20261001214000_app_config_sla_xp.sql:51`).
  - Cadência: dias **1, 3, 7, 14, 21** no Champions × **4 h/24 h/48 h** plano-D3, validade 7 dias (RN-05) e fila do gestor em 15 dias (RN-20) (`CH:supabase/migrations/20260420123930_76e7578c-8365-49dc-84a7-448a1307ab4f.sql:129-133`); o Gifts ainda manda lembrete diário (`GI:supabase/functions/quote-followup-reminders/index.ts:32,43`).
  - Validade do orçamento 30 dias em orçamento sem data/modelo × 7 (RN-05); motivo de perda sem "Atendimento" e opcional; crédito só na 1ª venda × RN-07..09/DD-22; régua de cobrança −3 dias e `wa.me` × DD-42; Bling com um token × DD-17/DD-23; férias sem diretor (todos com arquivo:linha no anexo 9.9).

## 6. Verificação

- `grep -P '(?<![A-Za-z0-9\-])D-?\d{1,2}\b'` no anexo: 0 ocorrências (só `plano-Dnn`, `DD-nn`, `RN-nn` e códigos locais).
- Busca por `http`, `atomicabr`, `token=`, `sbp_`, `eyJ` no anexo: 0 ocorrências.
- Nomes: busca por nomes de sócio/vendedor nos funis e etapas: só os dois funis da SPA 1790 (mascarados).
- Evidências novas citadas no cap. 08 conferidas em `origin/main` de 06/12: `Hello_V3/src/hooks/__tests__/useCallRecording.test.ts` (existe), `Hello_V3/.env.example:83-85` (variáveis SIP, valores não lidos), `Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-….sql` (existe). As demais evidências do anexo vêm dos relatórios B1/B2/B3 e não foram reconferidas uma a uma.

---

## MUDANCAS-E12 — Robôs de etapa lidos na tela + acessos do Bitrix (06/12/2026)

Editor E12. Insumos: `validacao/bx2/ROBOS/ROBOS-*.md` (127 arquivos) e `ROBOS-RESUMO.md`, `validacao/bx2/VALIDACAO-TELAS.md` (V-01…V-52), `validacao/bx2/ACESSOS-TELAS.md`, `validacao/n8n/N8N-N1.md`…`N8N-N5.md`, cru em `~/projetos/_tmp/claude/bx-ui/indice.json`. Orientações do dono de 06/12 seguidas: não consertar o legado (Bitrix/n8n/VPS), aprender e replicar melhorado; cartões das SPAs são de teste; SPA antiga e 2.0 viram uma herança só.

Arquivos tocados: **só** `capitulos/anexo-BITRIX24-AUTOMACOES-E-KANBANS.md` e `capitulos/anexo-GESTAO-DE-ACESSOS.md` (§2.6 e §4.10). O plano (`anexo-PLANO-REPLICACAO-BITRIX.md`) **não** foi editado. Nenhum caminho de webhook com código aleatório, segredo ou dado de contato foi copiado; pessoas só com nome e cargo.

## 1. Cruzamento pedido: BizProc manuais × n8n

Busca nos 5 relatórios do n8n (305 fluxos lidos nó a nó) por `bizproc.workflow.start`, `workflow.start`, `TEMPLATE_ID` e pelos IDs 4548, 4544, 4550, 4596, 4598, 4530, 4758, 4764, 4766, 4852:

| BizProc | Alguém do n8n inicia? | Evidência |
|---|---|---|
| **4764 / 4766** (Validar chave PIX / chave bloqueada) | **Sim** — o fluxo "PIX - Validacao" (ativo), chamado pelo robô 2028 da SPA 1136: chave nova → inicia 4764 (Compras confirma com o fornecedor); chave bloqueada → inicia 4766 | `validacao/n8n/N8N-N3.md` linha 74 (#219) |
| 4548, 4544, 4550, 4596, 4598, 4530, 4758, 4852 | Não aparece nenhum fluxo que os inicie. O fluxo do Escavador grava no cartão 2006, mas não inicia 4596/4598 (`N8N-N2.md` #137); os fluxos "Classificar Grupo Produto" e "Ranking" são **chamados** pelos BizProc, não os iniciam | `grep` nos 5 relatórios: só a linha 74 do N3 cita BizProc; nada nos JSON `wf_*.json` da pasta |

Resultado: dos 73 manuais do CRM, 6 são chamados por outro BizProc (V-31), **2 pelo n8n (4764/4766)** e 65 só rodam por clique. Limite: os relatórios descrevem os nós em texto; uma chamada sem o número do modelo escrito escaparia (NÃO VERIFICADO no JSON dos fluxos).

## 2. O que mudou em `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| §1 item 5 | "81 só rodam quando alguém chama; robôs de etapa só pela tela de 27/11, 3 confirmados" → 81 manuais (73 no CRM): 6 chamados por BizProc, 2 pelo n8n; robôs lidos inteiros em 06/12 (246 etapas, 107 funis, 230 modelos/1.620 ações, 20 simples, 0 gatilhos, 118 n8n/17 de teste) | V-27, V-28, V-31, RESUMO §1 |
| §1 item 6 | + 54 BizProc apagados (2º passo das cadeias quebrado; herança reconstrói a regra); 1502 com 3 robôs; robô 2440; 21 + 118 chamadas sem credencial | V-03…V-22, V-20, V-12, V-34 |
| §3 tabela | + linha "Robôs de etapa (tela)" | RESUMO §1 |
| §4 Área 1 | Lead: 7 robôs simples em 3 etapas, modelo 1 · Negócio 736 cria também a 2274; BizProc apagados · Item 1810: até 4 cartões na 2212 · **novo** 2274 (4356/4362, não herdar, plano-D6) | V-01, V-02, V-06, V-08, V-47, V-50 |
| §4 Área 2 | "1316/1320/1324 chamam o n8n" → robôs de **aplicativo removido**, não rodam · **novo** 1328 robô 2290 (LinkedIn) | V-24; `ROBOS-1328.md` |
| §4 Área 3 | Orçamento: o que faz cada robô; 490 → funil 30 "Validar Dados"; BizProc 2026/2496/2510/2720 apagados · Artes: **nenhum robô cria "Revisão de Layout"** · O.S.: 1458 copia o layout para a 2216 · **novo** 2018 (10 etapas) | V-03, V-04, V-05, V-09 |
| §4 Área 4 | 2212: 9 etapas, 2462 em produção **e** teste · 2216: **1280 não é desta SPA** (é da 1136), 3076 SPOT na URL de teste · 2226: **regra do 2440** (XBZ/SPOT → Lalamove) · **novo** 1998 (tiragem +2 % arredondada) e 2074 | V-10, V-11, V-12 |
| §4 Área 6 | 2178: + 4 modelos (2376, 3056, 3278, 4312) · **novo** 1478: 2154 é a **única tarefa de robô** ("Executar Triagem") | V-22, V-05 |
| §4 Área 7 | **novo**: 106 etapas com robô nos 10 kanbans de técnica (planejamento → estúdio; espera até o agendamento; peça piloto sem foto volta) | `ROBOS-1970.md` … `ROBOS-2050.md` |
| §4 Área 9 | 1452 (2272 só teste) · 1218 (1102 WhatsApp desligado) · 1222 (+3120, +1040 de teste) · 1230 (laço só Rodonaves) · 1234 (**1030 só muda de funil**) · Lalamove **16 etapas, não 11** · 1502 **3 robôs** (1530, 1534, 1538) · **novo** 1506 | V-14…V-20 |
| §4 Área 10 | 2006 (Criador vazio) · 1136: **2028 não chama o 4764** (o n8n inicia 4764/4766), 1276 de teste, funil 912 · NF: **1148/1238 não criam boleto**, 1202 NF Bling na URL de teste · **novo** 1674 (1256 de teste) | V-07, V-13, V-21, V-26, V-36, V-37; N8N-N3 #219 |
| §4 Área 11 | RH 1550 "robô → n8n RH-Escavador" → aplicativo removido, não roda (+1806) | V-23, V-24 |
| §4 Área 12 | **novo** 1266 (1476 de teste); 2280 sem automação habilitada | `ROBOS-1266.md`, RESUMO §5 |
| §5.4 | "0 gatilhos vale pela tela de 27/11 (459 telas); não dá para confirmar" → reconfirmado na tela: 457 funis lidos, 458 na lista; aplicativo `rest_ec315e…` removido, Whatcrm instalado | V-28, V-29, V-24 |
| §5.5 | "as tarefas 'Revisão de Layout' nascem do robô da 1114" → corrigido; + 118 chamadas dos robôs ao n8n | V-05, V-34, V-35 |
| **§5.11 nova** | Inventário completo: totais; 33 linhas por kanban (modelo → o que faz, n8n, BizProc apagado, herança com marca e cartão RB); lista dos 54 BizProc apagados + o que significa para a herança; quadro dos BizProc manuais × n8n; URL de teste (17 chamadas em **14** modelos — o V-25 dizia 13; o índice tem 14); aplicativo removido; responsáveis fixos (nome e cargo) | tarefa itens 1 e 3 |
| §6 cadeias | Nota da tela de 06/12 (V-33) no topo; A: 4530 manual; B: 4596/4598 manuais, n8n do Escavador só grava; C: 736 + 2274, 4544/4548/4550 manuais, 2028 → n8n → 4764/4766, + robô 2440; D: 4758 manual; F: RH 1550 não roda | V-33, V-06, V-13, V-12, V-24 |
| §7.8 linha "Tarefas que um robô cria" | "Revisão de Layout na 1114 · NÃO VERIFICADO" → só "Executar Triagem" (1478); Estoki [PARCIAL] (`ES:src/types/tarefas.ts:2-11`), Design [A CONSTRUIR] | V-05 |
| §8.1 | + **RB2-18** (transporte pelo fornecedor, robô 2440) e **RB2-19** (peça piloto sem foto volta para "Em Gravação") | V-12; `ROBOS-1296.md` etc. |
| §9.7 | + **DIV-AU09** (2440 × plano-D2: o Loggi decide o modal) e **DIV-AU10** (grupo da peça piloto × DD-39: quem aprova) | — |
| §10.2 | URL de teste: 4 robôs → 17 chamadas em 14 modelos · 2204/2206 → **54 BizProc apagados** · + 6 robôs de aplicativo removido, 17 itens desligados, robô 4074 (Hot Stamping atualiza cartão da Tampografia), robô 1846 (cartões "Teste"), SPA 2280 | V-25, RESUMO §2 e §5; `ROBOS-1312.md`, `ROBOS-1998.md` |
| §12 limites | 3 itens "robôs/gatilhos só pela tela de 27/11" → relidos em 06/12; fica fora só o conteúdo dos BizProc avulsos e a prova no JSON do n8n | V-27, V-28 |

Afirmações da VALIDACAO-TELAS sem mudança de texto porque o anexo já estava certo ou não tratava delas: V-30, V-32, V-38, V-39, V-40 (o disparo de 4518/4630 × 4548/4604 entrou na nota da §6 e no quadro de manuais), V-41, V-42 (conteúdo de BizProc, não conferível pela tela), V-43/V-44 (o anexo já dizia "ligação", §3), V-45 (não conferível), V-46, V-48, V-49, V-51 (aplicado no anexo de acessos).

## 3. O que mudou em `anexo-GESTAO-DE-ACESSOS.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| §2.6 | "encaixe: o arquivo ainda não existia; preencher" → tabela do que as telas mostram: 3 papéis do CRM (Administrador, SDR, Closer, com os níveis), 20 seções de Automação sem papel, 5 com papéis de rascunho, Tarefas (Colaborador **exporta e importa**), 8 processos e 4 listas, Outras configurações e telefonia (**lead por ligação de entrada e de saída nas 5 linhas**, **duplicados ligado**, tudo nasce "disponível para todos"); o que não foi lido; leitura para o desenho + [RISCO] | `ACESSOS-TELAS.md` §0–§6 |
| §4.10 | + quadro "Conferência da matriz contra as telas" (8 linhas: Closer igual; SDR edita todos = divergência; colunas de área sem equivalente; admin com integração; exportar tarefas × regra 8; linha de tarefas; nível padrão "aberto"; lead e duplicidade) | idem |

Nomes: só os que a tela mostra com cargo (Diretor, Coord. Tecnologia e Processos, Financeiro); os demais viraram "usuário".

## 4. Não aplicado (pertence a outro capítulo) — para o editor de cada um

| Onde | O que está velho | O que vale (fonte) |
|---|---|---|
| `anexo-AUTOMACAO-POR-ETAPA.md:364` | "Aprovação coordenador … robô da 1114 (19 tarefas abertas)" | Nenhum robô da 1114 cria tarefa; as 19 vieram de robô que não existe mais (V-05) |
| `anexo-AUTOMACAO-POR-ETAPA.md:445` e `:501` | "robôs 1148/1238" como origem de "Aguardando NF"/"NF emitida" | 1148/1238 só gravam frete; a emissão é 1202/1242 e o aviso de NF emitida é 1206/1246 (V-21) |
| `anexo-AUTOMACAO-POR-ETAPA.md:464` | "os 11 robôs da corrida" | 16 etapas com robô (V-19) |
| `anexo-AUTOMACAO-POR-ETAPA.md:474` | "4764/4766, robô 2028" | 2028 → n8n "pix-validar" → o n8n inicia 4764/4766 (V-13; N8N-N3 #219) |
| `anexo-TAREFAS-KANBAN-CALENDARIO.md:365` | "Revisão de Layout (robô da SPA 1114)" | idem V-05; a única tarefa de robô é "Executar Triagem" (1478) |
| `08-BITRIX24-DE-PARA.md:75` e `:140` | tarefas de robô "Revisão de Layout"; robôs de etapa/gatilhos sem prova pela API | V-05; robôs e 0 gatilhos lidos pela tela em 06/12 (§5.11 do anexo Bitrix) |
| Plano `anexo-PLANO-REPLICACAO-BITRIX.md` | Cartões que citam "robô 1272"/"2028 → 4764" seguem válidos como "legado ensina"; nenhuma alteração necessária além do cartão novo abaixo | — |

## 5. CARTÕES NOVOS PROPOSTOS

Um só robô descoberto não tem cartão no plano: o **2440** (a escolha do transporte pelo fornecedor). Os demais robôs novos da §5.11 já são cobertos por cartões existentes (coluna "Herança" da §5.11: RB-040, RB-073, RB-069/070, RB-098/100/104/121, RB-113/114/117, RB-125, RB-141, RB-153, RB-159, RB-160, RB-186, RB-020). Conferência de código: `git grep -i xbz` em `Loggi_Flow_V2` `origin/main` (bd59b3d6) = 0 ocorrências; `git grep -i lalamove` em `Promo_Supply_V2` `origin/main` (97628cfa), `src/` e `supabase/functions/` = 0 → [A CONSTRUIR].

Texto pronto no formato da tabela do plano (Onda 4, faixa LO, depois do RB-084):

| ID | Repo | Tam. | O que fazer (reaproveita · evidência) · Cobre | Evento · Regra | Pronto quando | Depende | Dono |
|---|---|---|---|---|---|---|---|
| RB-2xx (novo) | LO | P | **Modal sugerido pelo fornecedor da compra**, como critério do Loggi (não do Supply): compra da XBZ → "interno São Paulo pelo Lalamove", entregue no endereço padrão de estoque; compra SPOT com local de coleta = a transportadora contratada → Lalamove; SPOT sem esse local → transportadora contratada; outro fornecedor → sem sugestão (a logística decide pela cotação). A regra fica numa tabela de critérios editável pela coordenação de Logística, não no código. Junto: aviso "rastreio iniciado" ao responsável do acompanhamento, pelo Zapp. Reaproveita o tipo de coleta do Loggi (`LO:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:2`, hoje só `lalamove`/`transportadora`) e o pedido de corrida do RB-089. Cobre: robô 2440 da SPA 2226 (`anexo-BITRIX24-AUTOMACOES-E-KANBANS.md` §5.11, RB2-18, DIV-AU09). Legado ensina: no Bitrix a regra estava presa ao ID do fornecedor e ao ID da transportadora; os outros fornecedores ficavam sem regra | #18 `compra.coleta_autorizada`; plano-D2; RB2-18 | Três compras de teste (XBZ; SPOT com local de coleta = transportadora contratada; SPOT sem local) chegam ao Loggi com o modal sugerido certo; a de outro fornecedor chega sem sugestão e vira tarefa à Logística; o responsável recebe "rastreio iniciado" | RB-083, RB-084, RB-089 · RB-048 (envio pelo Zapp) | DDL (tabela de critérios) |

## 6. Próximos passos

1. Corrigir as 6 frases antigas dos outros capítulos (seção 4 acima) — o editor do anexo de automação por etapa, das tarefas e da Parte 8 · `capitulos/anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-TAREFAS-KANBAN-CALENDARIO.md`, `08-BITRIX24-DE-PARA.md`.
2. Levar o cartão novo do 2440 ao plano (Onda 4, faixa LO) — quem edita o plano · `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md`.
3. Somar às decisões do dono (anexo de acessos §6) a pergunta "o SDR edita empresa de outro vendedor?", que a tela do Bitrix mostrou liberada · `capitulos/anexo-GESTAO-DE-ACESSOS.md` §6.

---

## MUDANCAS-E13 — v1.3: jornada (Parte 3) e estado real / plano (Parte 9) (06/12/2026)

Editor E13. Arquivos editados: **só** `capitulos/03-JORNADA-DO-PEDIDO.md` e `capitulos/09-ESTADO-REAL-E-PLANO.md`. Cópias de antes:
`validacao/e13/03-antes-E13.md` e `validacao/e13/09-antes-E13.md`.

## 0. Como foi feito (reprodutível)

Seis extrações por passo, somente leitura, em `validacao/e13/` (publicáveis em `fontes/`):

| Arquivo | Insumo | Conteúdo |
|---|---|---|
| `n8n-A.md` | `validacao/n8n/N8N-N1.md`, `N8N-N2.md` | 170 fluxos: 103 na jornada, 67 fora; achados gerais |
| `n8n-B.md` | `N8N-N3.md`, `N8N-N4.md`, `N8N-N5.md` | 160 fluxos: 87 na jornada, 73 fora; totais do n8n (305 = 137/117/51) |
| `bitrix-robos.md` | `bx2/ROBOS/*.md`, `bx2/VALIDACAO-TELAS.md` | robôs por passo (241 modelos/robôs simples na jornada); 22 correções gerais; V-01..V-52 |
| `automacao-tarefas.md` | `anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-TAREFAS-KANBAN-CALENDARIO.md` | robô por coluna, travas, tarefa, time, sistema e Zapp por passo; transversais; 6 divergências |
| `plano-rb.md` | `anexo-PLANO-REPLICACAO-BITRIX.md` | RB por passo (150 em passos + 74 sem passo = 224), ondas, 48 lotes, DEC-01..19, corte, prova |
| `falhas-fa.md` | `anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md` | FA por passo (36) + transversais (20) = 56; os 15 mais graves |

A seção 3.11 é gerada por `validacao/e13/gera_311.py` (cabeça fixa em `secao-3.11-cabeca.md`; 3.12 a partir de `MUDANCAS-E11.md`).
PRs conferidas com `gh pr view`/`gh pr list` em 06/12/2026 à noite. Código conferido em `origin/main` do Fast (6 arquivos).

## 1. Aplicado em `03-JORNADA-DO-PEDIDO.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| Fase 1, prazos | "retorno do orçamento ao cliente em 4/24/48 h (BizProc 4852)" → prazo para o orçamento **sair da fila (ser montado)**; 4852 manual, nenhum robô o chama; não é follow-up; pergunta ao dono (DEC-06) | E11 Parte 3 P07; RB2-06, RB1-A01, DIV-A13; `ROBOS-RESUMO.md` §2 item 2; BX-B2 D-07 |
| P31 HOJE | "fila só por técnica — estúdio, máquina e capacidade [A CONSTRUIR]" → ordem com máquina e calendário por máquina [CONSTRUÍDO] (`CalendarTimeline.tsx:263`, `useSchedulingData.test.tsx`, conferidos); 50 postos/15 tipos, reserva e capacidade [A CONSTRUIR] | E11 Parte 3 P31; DIV-B08; RB3-10, RB1-B08 |
| P32 HOJE | "o Fast tem só o cadastro básico" → `technical_sheets` [CONSTRUÍDO] com testes (conferidos); parâmetros estruturados [A CONSTRUIR] | E11 Parte 3 P32–P33; DIV-B11 |
| P33 HOJE | tarefa de embalagem "[CONSTRUÍDO, SEM TESTE]" → [CONSTRUÍDO] (4 arquivos de teste conferidos) | E11 Parte 3 P32–P33; DIV-B09 |
| Antes da 3.0 | aviso "Novo na v1.3" apontando 3.11 e 3.12 | — |
| **3.11 (nova)** | Mapa por passo P01..P45 + P32b com 6 cabeçalhos fixos: fluxos n8n (tabela com id, ativo, o que faz, defeito, herdeiro, RB, fonte — 190 linhas), robôs do Bitrix na tela (151 linhas), robôs-alvo e travas (269), tarefas DD-88 com time/sistema/Zapp (57), cartões RB (150 distintos), FA (36 distintos); 3.11.0 com 15 achados do Bitrix (B-01..B-15), 19 padrões do n8n (N-01..N-19) e o motor/divergências do alvo | N8N-N1..N5; bx2/ROBOS; VALIDACAO-TELAS; anexos de automação, tarefas, replicação e falhas |
| **3.12 (nova)** | Tabela "PARA OUTROS CAPÍTULOS — Parte 3" do E11 inteira (P03–P05 … P27/P41/P43), com aviso de que RB1-/RB2-/RB3- são regras do Bitrix e não cartões RB-nnn | `MUDANCAS-E11.md` §5 |

Marcas dos passos (índice da 3.0): **nenhuma mudou** (só partes de P31, P32, P33).

## 2. Aplicado em `09-ESTADO-REAL-E-PLANO.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| 9.1 "Em andamento" | Finance #770 aberta; expurgo "PR não localizada (NÃO VERIFICADO)" → #770 fechada e incorporada à #750, #776 aberta; expurgo desligado e aplicado (#3714) | `gh pr view` 06/12 |
| 9.1 (novos itens) | executado em 06/12; plano novo = replicação (224 RB, ondas 0–8, 48 lotes, DEC-01..05); legado lido (305 fluxos; 457 funis) | BRIEF-V1.3; plano-rb; ROBOS-RESUMO |
| 9.2 | + recontagem v1.3 (nenhuma marca muda; P10/P23/P02 com PRs; partes P31/P32/P33 → [CONSTRUÍDO]) + placar de herança do Bitrix (254 linhas 31/7/118/65/33; 38 regras 9/4/10/13/0 +2) | E11 Parte 9; anexo Bitrix §7.1 |
| 9.3 C1, C6 | + correção em PR (Gifts #4529, RB-033; Supply #865, RB-008) | `gh pr view` |
| 9.4 | tabela de ondas 0–5 → **ondas 0–8 do plano de replicação** (cartões, com migration, sistemas, o que destrava, conexões C-nn, onda da v1.2, estimativa); 48 lotes por sistema; DEC-01..05 aprovadas + DEC-06..19 pendentes; corte por área; antes de desligar o Bitrix (E11); cartões de prova; legado → requisito; o que não se constrói; tabela antiga guardada para rastreio | anexo de replicação §0, §2–§8; BRIEF-EXECUCAO; E11 Parte 9 |
| 9.4 "Espinha de eventos" | DP "Onda 5" → Onda 0 (RB-006) | plano-rb |
| 9.4.1 | Expurgo → [CONSTRUÍDO] desligado e aplicado; Carteira + Singu #557/#561; Pagamento a fornecedor + Finance #772 e Supply #865 + divergência chave PIX no Finance × Singu | `gh pr view`; corpo das PRs |
| 9.5 Zapp | expurgo "em andamento" → desligado e aplicado | #3714 |
| 9.6 | nota sobre "Onda 0/0.5"; linha do expurgo → resolvido + vigiar #3709; + 4 linhas: senhas SIP pelo MCP do Bitrix, `PIX - Validacao` sem filtro, 118 webhooks em robôs (12 de teste ativos), chave Lalamove em 9 fluxos e receptores que aprovam tudo | E11 Parte 9; N8N-N3/N4; ROBOS-RESUMO |
| **9.7 (nova)** | 12 linhas de PR com link, estado, CI e o que falta | `gh pr view` 06/12 |
| **9.8 (nova)** | os 15 FA mais graves com horizonte, "só o dono" e estado hoje (FA-45 resolvido) + resumo dos 41 restantes e do que deu certo | anexo de falhas §1, §4–§6 |

## 3. Não aplicado (e por quê)

- **E11 "PARA OUTROS CAPÍTULOS" das Partes 2, 4, 5, 6, 7, 8-B e 10**: não são capítulos do E13.
- **Para a Parte 10 (decisões/glossário)** — divergências achadas nesta edição: (a) DEC-05 aprovada "O.S. fechada guardada no Design" × recomendação do anexo "interna → Fast; externa e fabricado → Supply" (compatíveis se o Design guarda e envia; confirmar no RB-068); (b) Finance #772 guarda a chave PIX no Finance × RB-015/DD-43 (ficha do fornecedor no Singu); (c) evento Lux → Singu com dois nomes (`empresa.icp_captada` × `empresa.icp_encontrada`); (d) regra 30 marcada P39→P42 × robô da NF de venda em P40; (e) alçada escrita "analista **ou** coordenadora até R$ 5.000" em `anexo-AUTOMACAO-POR-ETAPA.md:198` × "analista; acima só coordenadora" (DD-43); (f) "19 decisões travam 45 cartões" × 46 contados.
- **Para o `anexo-PLANO-REPLICACAO-BITRIX.md`** (não é do E13): §9 põe o N2-163 (Normalizador do Singu) na faixa de NF; 43 fluxos sem cartão (18 do N1/N2 e 25 do N3–N5, 15 da premiação de vendas P44) — falta cartão ou decisão "não construir"; a comissão (P44) não tem robô nem regra numerada; o P32b não tem regra de tarefa.
- **Para o `08b-N8N-AUTOMACOES.md`**: os 19 padrões N-01..N-19 da 3.11.0 e a lacuna de numeração N1×N2 (posições 71–85, lidas no N5).
- **Para o anexo do Bitrix**: achado novo da leitura de tela — bloco «TIPO DE ENTREGA» desligado no robô 736 pode impedir a criação de Itens 2054/Planejamento 1452 no ganho (NÃO VERIFICADO em execução); robô 1844 com +2%; defeitos 4074/1846/2208/2016/1206.
- Nomes de pessoas além de nome + cargo dos relatórios-fonte (lista de responsáveis do Bitrix) não foram copiados para os capítulos fora do que as extrações já traziam com cargo.
- Contagem de robôs por passo na 3.11 é por **linha** (uma linha pode agrupar vários modelos de etapa, ex.: P32 = 10 linhas para 86 modelos); o total por modelo está em `bitrix-robos.md`.
- FA-53 (WhatsApp parado) não foi reconferido nesta edição (NÃO VERIFICADO); aplicação em produção das migrations da Singu #557 e deploy da edge do DP #1042: NÃO VERIFICADO.

## 4. Verificação

- Seção 3.11 e 9.x: busca por `https?://` fora dos links do GitHub, `atomicabr`, `sbp_`, `eyJ…`, caminhos de webhook: 0 ocorrências de segredo (os ids de fluxo n8n são identificadores, não credenciais).
- Busca por código de decisão solto (`D-nn`/`Dnn`) nas partes novas: só códigos de achado já existentes (ex.: `COB-C3 D06`, `RB1-D06`), nenhum de decisão.
- Cobertura: 224/224 RB (150 em passos + 74 na Parte 9 por onda/lote/corte); 56/56 FA (36 em passos + 15 graves na 9.8 + resumo dos restantes); 190 linhas de fluxo n8n em passos, os de fora da jornada listados nas extrações.
- Evidências novas conferidas em `origin/main` (Fast_Gravacoes_V2, 06/12/2026): `src/components/calendar/CalendarTimeline.tsx:263`, `src/features/jobs/hooks/useSchedulingData.test.tsx`, `src/features/packaging/services/packagingService.test.ts`, `src/features/packaging/types/packaging.schema.test.ts`, `src/pages/PackagingKioskPage.error.test.tsx`, `tests/e2e/packaging.spec.ts`, `src/hooks/technical-sheets/useTechnicalSheetVersions.test.tsx`, migration `20251213164630_…sql` (cita `technical_sheets`).

---

## MUDANÇAS — E14 (v1.3, 06/12/2026) — `capitulos/04-DEPARTAMENTOS.md` e `capitulos/05-COLABORADORES.md`

Brief: `validacao/BRIEF-V1.3.md` (+ V1.1, V1.2). Cópias de antes da edição: `/tmp/claude-1000/s/781601068797/scratchpad/04-antes.md` e `05-antes.md` (scratchpad, descartável).

## 1. O que entrou na Parte 4 (`04-DEPARTAMENTOS.md`)

| # | Onde | O que mudou (1 linha) | Origem |
|---|---|---|---|
| 1 | Cabeçalho "Fontes" | + lista das fontes v1.3 e ponteiro para este registro | BRIEF-V1.3 |
| 2 | **Nova 4.0-A** (antes da 4.1) | Tabela T: time × sistema onde vê as tarefas (DD-88) × quadros e colunas × regras gatilho→tarefa × robôs (nº de linhas) × cartão RB de adoção × área do corte; placar dos robôs (122 linhas: 12/1/47/57/4; AUTO 80, GENTE 34, FÍSICO 8) e das 31 regras (0/1/13/17/0) | anexo-TAREFAS §0, §2.8, §3; anexo-AUTOMACAO §3.12; anexo-PLANO-REPLICACAO RB-001..224, §3 |
| 3 | 4.0-A | Regras comuns a todos os quadros: regra no sistema dono editada pelo coordenador; 2ª aprovação para robô sensível (DEC-19); travas na função; sistema não mexe no banco do outro; avisos pelo Zapp; Task Gifts só lê; tarefa vai ao cargo; tarefas avulsas (107) | anexo-AUTOMACAO §1–§2; anexo-TAREFAS §2.4–§2.7; VALIDACAO-TELAS V-52 |
| 4 | 4.0-A | O que o Bitrix tem de automação de verdade (246 etapas, 0 gatilhos, 54 BizProc apagados, 118 chamadas ao n8n, 17 de teste, só o 1478 cria tarefa; cartões das SPAs são de teste) | `validacao/bx2/VALIDACAO-TELAS.md` §1 |
| 5 | 4.0-A | Acessos: Bitrix hoje (3 papéis no CRM com membros; 20 de 23 seções sem papel; papéis de rascunho; Tarefas com 3 papéis e Colaborador que exporta; 8 processos e 4 listas; 9 departamentos sem chefe; contas a revisar) × proposta (Central de Acessos no DP V3, níveis 0/P/D/DS/A/T/NEG/+prazo, ações, admin parcial, exportar desligado, `promo-acessos`, 5 decisões do dono) | `validacao/bx2/ACESSOS-TELAS.md` §0–§4; anexo-GESTAO §2, §4, §6 |
| 6 | 4.0-A | n8n: placar 305 = 137 ativos / 117 desligados / 51 arquivados; "ERP escondido"; regra do que muda; riscos que atingem times | N8N-N5 §7; N8N-N1 §1; FA-27 |
| 7 | 4.0-A | Tabela "Execução já feita em 06/12" com estado conferido por `gh pr view`: promo-tarefas#1 (mergeada), Finance#772 (aberta), Supply#865 (aberta), DP#1042 (mergeada, vale 30 %), DP#1045 (aberta, feriados), Gifts#4529 (aberta), Champions#1079 (aberta), Finance#770 (fechada, incorporada à #750 aberta), Zapp#3714 (mergeada) | BRIEF-V1.3 "Execução já feita"; `gh pr view`/`gh pr list` em 06/12/2026 |
| 8 | 4.1 a 4.15 | **Bloco "v1.3 — trabalho no sistema"** em cada departamento, com sub-itens fixos: onde vê e faz as tarefas; robôs do quadro (coluna → robô → marca); tarefas que nascem para o time (nº da regra); acessos Bitrix hoje × proposta; ganho de trabalho manual; n8n hoje → o que muda; regras do Bitrix e correções | anexo-AUTOMACAO §3.1–§3.11 e §4; anexo-TAREFAS §3; ACESSOS-TELAS; anexo-GESTAO §4.10; N8N-N1..N5; MUDANCAS-E11 §5 |
| 9 | 4.1 | Inteligência de Dados fora da tabela da DD-88 → proposta Singu, decisão pendente; robôs de 1316/1320/1324 usam aplicativo removido | DD-88; VALIDACAO-TELAS §1 item 8 |
| 10 | 4.2 | Leads de ligação (473 de 474) não são clientes novos; telefonia cria lead para entrada e saída | RB3-02; VALIDACAO-TELAS V-43 |
| 11 | 4.3 | Teto do rodízio = **100 por semana por closer**; código 250 global, anel fixo, ligado por SQL direto → [DEFEITO] | FA-49 |
| 12 | 4.6 / 4.14 | "Só Compras e Logística pedem pagamento" + DP se o dono confirmar | MUDANCAS-E11 §5 (pergunta 10); DIV-G08, DIV-E04; DD-67; DEC-14 |
| 13 | 4.7 | Lalamove V2 [CONSTRUÍDO, SEM TESTE] → **[CONSTRUÍDO]** na corrida automática (240 arquivos de teste conferidos em `origin/main`); Loggi `homologada DEFAULT TRUE` → [DEFEITO] (conferido: `Loggi_Flow_V2/supabase/migrations/20251215123841_…sql:20`); corridas mínimas 70 × 100 × 50 e novato aprovado pelo código; formato do endereço | DIV-D11; DIV-D04; FA-50; perguntas 5 e 6 do E11; DEC-10, DEC-11 |
| 14 | 4.8 | Robôs 1530/1534/1538 da Entrada; alertas que iam a uma pessoa da TI passam aos papéis do Estoki | VALIDACAO-TELAS §1 item 6; anexo-AUTOMACAO §4 |
| 15 | 4.10 | RN-12 superada pela DD-39; Fast já tem agenda por máquina com teste (**[A CONSTRUIR] → [CONSTRUÍDO]**, arquivos conferidos em `origin/main`); `technical_sheets` existe com testes (FTPT **[A CONSTRUIR] → [PARCIAL]**); Fast com perda 5 % e reserva por técnica → [DEFEITO] | DIV-G06; DIV-B08; DIV-B11; FA-50 |
| 16 | 4.11 | Manuseio [CONSTRUÍDO, SEM TESTE] → **[CONSTRUÍDO]** com testes (4 arquivos conferidos em `origin/main`) | DIV-B09 |
| 17 | 4.13 | PRs: Finance #770 fechada sem merge e incorporada à #750; regra R-N1-01 (NF de venda depois da entrega; >3 dias = urgente); n8n da NF e da aprovação de pedidos (para em janeiro); contas Bling divergentes N1 × N2/N3 → DEC-03 | `gh pr view`; N8N-N1 §3; N8N-N1/N2 "Divergências" |
| 18 | 4.14 | Quadro Contas a Pagar com "mover = aprovar"; regras RB1-C10, RB1-C13, RB1-C09, RB1-C16, RB1-C01, RB3-04; teto do robô 1272 revogado; herdeiros contra o dono (DIV-C01, C02, C11); PR #772 e #865; FA-10 (folha fora do Finance; DP#1033 mergeada gera CNAB 400) | MUDANCAS-E11 §5 Parte 4; anexo-BITRIX24 §RB1/RB3/DIV; FA-10; `gh pr list` |
| 19 | 4.15 | DP: RB1-E01 (hora extra 55 % — pergunta 7), E02, E03, E04, E05, E06, E07, E08, E09, E13, E16; RB3-12; férias sem diretor (DIV-E01, conferido em `useFeriasAprovacao.ts`); vale 30 % [CONSTRUÍDO] (PR #1042, `limite.ts` conferido); n8n do vale com agenda solta e sem teto; Sentinela (LGPD). RH: RB1-E10, E14, E15. TI: RB1-E17; admin técnico sem dado de negócio; integrações como o Diretor; FA-55. Limpeza (pergunta 12; DIV-E08). **Marketing: a regra "180 dias" do disparo em massa marcada como superada pela ADR-007 "todos aptos"** | MUDANCAS-E11 §5 Parte 4; anexo-BITRIX24 §RB1; FA-46; FA-48; FA-55 |
| 20 | **Nova 4.16** | n8n por time: tabelas completas (fluxo, estado, o que faz hoje, herdeiro com marca e evidência, fonte com posição), regras novas e contradições por time, defeitos de segurança e dinheiro por time, divergências N1 × N2, placar N5 §7 — posições 1–170 (N1/N2) e 171–305 + arquivados (N3/N4/N5). Nenhum segredo copiado (busca por `http`, `sbp_`, `eyJ`, e-mail e telefone: 0) | `validacao/n8n/N8N-N1.md`…`N8N-N5.md`, lidos por dois agentes de apoio em 06/12/2026 |
| 21 | 4.16 | Códigos `D14`, `D26`, `D30`, `D31` soltos dos relatórios n8n trocados por `plano-Dnn` (8 ocorrências) | regra de numeração (BRIEF-V1.1 item 2) |

## 2. O que entrou na Parte 5 (`05-COLABORADORES.md`)

| # | Onde | O que mudou | Origem |
|---|---|---|---|
| 1 | Cabeçalho | + fontes v1.3 | BRIEF-V1.3 |
| 2 | **Nova 5.0** | Tabela por cargo (29 linhas): sistema · quadro (DD-88), tarefas que chegam sozinhas (regras), o que o robô faz, o que sobra, acesso no Bitrix hoje, proposta de acesso; tarefas delegadas (107) passam ao kanban do cargo | MUDANCAS-E11 §5 Parte 5; anexo-TAREFAS §3; anexo-AUTOMACAO §3–§4; ACESSOS-TELAS; anexo-GESTAO §2.2, §4.10 |
| 3 | 5.0 | Ganho por papel: ~158 → ~37 toques por pedido (−77 %), ~4 h por pedido; volume NÃO MEDIDO | anexo-AUTOMACAO §4 |
| 4 | 5.0 | Tipos de contrato (RB1-E12); proposta com remuneração variável do Task Gifts (RB1-E11; DIV-E05; pergunta 11); contas do Bitrix a decidir antes do corte | MUDANCAS-E11 §5 Parte 5; anexo-GESTAO §2.2, §6 |
| 5 | 5.2 Closer | teto 100/semana por closer; código 250 global [DEFEITO] | FA-49 |
| 6 | 5.6 Faturamento (Clarkson) | correção da trava PIX e da alçada na PR Finance #772 (aberta) | `gh pr view 772` |
| 7 | 5.4 Comprador | "Pedir pagamento" por OC na PR Supply #865 (aberta, RB-008) | `gh pr view 865` |
| 8 | 5.7 DP | teto de 30 % do vale [CONSTRUÍDO] (PR DP #1042 mergeada; antes 40 %) | `gh pr view 1042` |
| 9 | 5.7 TI | pessoa única na produção bancária, nos fluxos n8n e no QR (FA-55) | FA-55 |
| 10 | 5.10 Ausência e saída | estado [A CONSTRUIR]: ninguém ouve o desligamento; "revogar acessos" é caixa de marcar; 2 ex-colaboradores ativos no Bitrix | FA-07 |
| 11 | 5.13 | DP entre quem pede pagamento, se o dono confirmar | pergunta 10 do E11; DIV-G08, DIV-E04 |

## 3. Conferências feitas nesta edição (só leitura)

- `gh pr view/list` em 06/12/2026: promo-tarefas#1, Finance#770/#750/#772, Supply#865, DP#1042/#1045/#1033, Gifts#4529, Champions#1079, Zapp#3714.
- `git -C ~/projetos/<Repo> cat-file/grep origin/main` (fetch em 06/12/2026): Fast `CalendarTimeline.tsx`, `useSchedulingData.test.tsx`, `packagingService.test.ts`, `PackagingKioskPage.error.test.tsx`, `tests/e2e/packaging.spec.ts`, `technical_sheets` em migrations; Loggi `homologada BOOLEAN DEFAULT TRUE` (`20251215123841_…sql:20`); DP `useFeriasAprovacao.ts` (gestor → RH, sem diretor) e `adiantamento-salarial/limite.ts`; Lalamove 240 arquivos de teste.
- As demais evidências arquivo:linha vêm dos anexos e dos relatórios N8N/BX e **não foram reconferidas uma a uma**.

## 4. O que NÃO apliquei e por quê

| Achado | Motivo | Para onde vai |
|---|---|---|
| Registrar a DD-88 na Parte 10; numerar as 13 perguntas do E11; CONFLITO RN-18 × plano-D16; marcar RN-12 superada no glossário | Pertence à Parte 10 (E10); nos meus capítulos as perguntas aparecem como "pergunta n do E11" com o DEC-xx correspondente | `10-DECISOES-E-GLOSSARIO.md` |
| Corrigir a DD-41 ("100 por semana" → "por closer") e a DD-52 (b) | Parte 10 | `10-DECISOES-E-GLOSSARIO.md` (FA-49) |
| Regra "180 dias" do disparo em massa em `A-CATALOGO:631` e `02-FONTES:51` | Outros capítulos; aqui só marquei a 4.15 | A-CATALOGO e 02-FONTES (FA-46) |
| Itens do E11 para Partes 3, 6, 7, 8, 8-B, 9 (P03–P43, pontes no Bitrix, Hello, malha de eventos, placar de herança) | Outros capítulos | conforme `MUDANCAS-E11.md` §5 |
| Inteligência de Dados, Marketing, Importação e Manutenção sem quadro na DD-88 | Não decidido pelo dono; registrei como "decisão pendente — ver Parte 10.2" sem número | Parte 10.2 (E10 numera) |
| Possível lacuna de leitura de ~15 fluxos não arquivados entre "CALC – Vendas Mensais" e "cerebro-pendencias" (numeração N1 × N2) | NÃO VERIFICADO; citado na 4.16.1 "Divergências" | quem refizer a leitura n8n |
| `validacao/MUDANCAS-E12.md` (robôs das telas) | Não existia em 06/12/2026 durante esta edição | próxima versão |
| Hora extra "50 % fixo no DP V3" | Afirmação do E11/B1; arquivo exato não reconferido — marcado NÃO VERIFICADO | — |
| Conferir no DP V3 os tipos de contrato (RB1-E12) | Não conferido — NÃO VERIFICADO | — |

---

## MUDANCAS-E15 — v1.3: Partes 2, 6, 7 e 8-B (06/12/2026)

Editor E15. Arquivos: `capitulos/02-FONTES-DA-VERDADE.md`, `capitulos/A-CATALOGO-DE-SISTEMAS.md`, `capitulos/B-MATRIZ-DE-INTEGRACOES.md`, `capitulos/08b-N8N-AUTOMACOES.md`. Só leitura em repositórios e no n8n (1 `n8n_get_workflow` do `B5ugdCvEJ1pyKAEO`). Nenhum valor de segredo copiado (varredura por `eyJ…`, `sbp_`, `rest/<n>/<token>`, e-mails e números longos: só nomes de campo do Bitrix e 2 e-mails corporativos de alerta já citados no N2).

## 1. Parte 8-B — reescrita (`08b-N8N-AUTOMACOES.md`, 19,7 KB → 289 KB)

| Mudança | Origem |
|---|---|
| "253 fluxos / 135 ativos / 80 visíveis" → **305 fluxos: 137 ativos, 117 desligados, 51 arquivados** | N8N-N5 §7; N8N-N1 cabeçalho |
| §8B.1 resumo (12 linhas) e §8B.2 totais por área, por estado, dependência do Bitrix (185; 83 ativos), cartões RB (104) e marca do herdeiro | N1–N5; anexo RB §9 |
| §8B.5 **inventário completo dos 305** em 12 áreas: pos, id, nome, estado, relatório de origem (Rel.), gatilho, o que faz (resumo), Bitrix?, herdeiro, RB-nnn, marca. Gerado por script das tabelas N1–N5 (N4 §2.b acrescenta [N4]) | N1 §2, N2 §2, N3 §2 e §7, N4 §2.a/§2.b, N5 §2.a/§2.b |
| `Campeonato 100 + 100` (único id sem detalhe em nenhum relatório) lido pelo E15: manual, bot 28112, 9 destinatários; regras fechamento do mês 28–30 (>R$ 100 mil e 1º = R$ 1.000) e semana (R$ 200 mil e 1º = R$ 1.000); segredo: token Bitrix usuário 14 + CLIENT_ID (sem valor) | `n8n_get_workflow` 06/12 |
| §8B.6 **139 chamadas Bitrix → n8n**: 118 dos robôs agrupadas por caminho com SPA chamadora e fluxo casado pelo caminho do gatilho; **17 em `/webhook-test/`** (Silk ×5 desligados, Cancelar-Pedido-SPOT, Comprovante-Entrega-LOG, Cotacao-Automatica-Plane-LOG, Enviar-Mensagem-COT-Fornecedor-Compras, nfe-bling, nfe-bling-endereco-diferente, 6 mascarados); 21 dos BizProc com posição no inventário | bx2/ROBOS/ROBOS-RESUMO §2.3 e ROBOS-<SPA>.md; anexo Bitrix §5.5 |
| §8B.7 regras escondidas (todas, com "Onde entra"), §8B.8 contradições, §8B.10 segredos por fluxo sem valor, §8B.11 mortos/duplicados (+ correções N4 ao N3): texto integral dos §3/§4/§5/§6 de cada relatório | N1–N5 |
| §8B.9 **48 defeitos**, cada um com requisito do herdeiro e RB — nenhum cartão de conserto no n8n | orientação do dono 06/12; N1–N5; anexo RB |
| §8B.12 uso real visível (27 fluxos com execução ou erro) | coluna "Uso real" N1–N5 |
| §8B.3/§8B.4/§8B.13 mantidos da v1.2 com correções: `NFe Bling` não emite; GIFTS-STORE vai ao vendedor da lista de 7; Painel Cotação Sync cota 13; regra 10 "não consertar o legado" | N2 resumo 3–4; N3 resumo 5 |
| "Ação: trocar códigos e senhas…" → decisão do dono (DEC-18); obrigatório é o herdeiro nascer assinado (RB-004) | orientação do dono; anexo RB §7 |

## 2. Parte 2 (`02-FONTES-DA-VERDADE.md`)

| Mudança | Origem |
|---|---|
| Fornecedores/chave PIX: "Singu não tem tabela de chave PIX" → `pix_accounts` existe (`Singu_V2/supabase/migrations/20260319185913_create_pix_accounts_table.sql`; RLS religada em `20261127000000_…:103,138`), [PARCIAL] | K4-09, FA-14; conferido em `origin/main` |
| **Dono da chave PIX** = Singu (RB-015 sobre `pix_accounts`); Finance com cópia de leitura `fornecedor_chaves_pix` (PR #772) por `fornecedor.chave_pix.validada/.bloqueada`, paga só se validada; transição no Finance até o RB-015 | mensagem do coordenador (decisão técnica coerente com DD-43) |
| Feriados: Champions → **DP V3** (DEC-02), PR DP #1045 aberta | brief v1.3; `gh pr list` |
| Gravadora parceira só com aval do Coordenador de Compras (DD-62) | MUDANCAS-E11 §5 Parte 2 (DIV-C09) |
| Linhas novas em 2.1: **Tarefas** (dono = sistema do time; código `promo-tarefas`; Zapp cópia editável, dono vence) e **Acessos** (DP V3 Central de Acessos; `promo-acessos`) | anexo tarefas §0/§2.4; anexo acessos §0/§4.2 |
| 2.2 Pedido de compra em **5 lugares** (+ Painel Compras VPS; botão quebrado do Gifts `PurchaseOrderModal.tsx:60`) | K4-09, K4-05 |
| **2.3-A nova:** duplicidades (pedido de compra 5, fornecedor 4, transportadora 5, chave PIX 4, crédito com fornecedor, orçamento/pedido com Apps Script "CRM Vendas", operação real nos painéis VPS, colaborador, treinamento/assinatura/recrutamento, CRM do Fator X, estoque) com dono decidido ou pendente | K4-05, K4-09, K2-06; FA-13, FA-14, FA-26, FA-28 |
| 2.5: ids de tarefa e de acesso; **ID universal** (id do Singu + CNPJ em todos; `dp_colaborador_id` no login; CNPJ alfanumérico) | FA-13, FA-07 |

## 3. Parte 6 (`A-CATALOGO-DE-SISTEMAS.md`)

| Mudança | Origem |
|---|---|
| Bloco **"Complemento v1.3"** em 21 fichas (Champions, Gifts, Singu, Lux, Zapp, Hello, Fuxico, Design, Supply, Fast, Estoki, Loggi, Lalamove, Finance, DP V3, Visão, Sentinela, Task Gifts, Promo Brindes V1, Brindes Sicoob, Fator X): quadros DD-88 e regras gatilho→tarefa; robôs por etapa com marcas; acessos hoje (§3.1) + riscos R#; acessos no alvo; fluxos n8n herdados (principal/secundário, ativos com marca); cartões RB por onda (e DDL); FA-nn que citam o sistema; estado do código com evidência e PRs de 06/12 | anexos de tarefas, automação, acessos, RB, falhas; 8B.5 |
| Fichas novas **promo-tarefas** (repo privado criado 06/12; PRs #1 e #2 mescladas; `VERSION` 0.2.0) e **promo-acessos** ([A CONSTRUIR]); 2 linhas no Mapa rápido | `gh pr view`; `git ls-tree origin/main`; anexo acessos §4.9 |
| Fichas curtas novas na §9: **Painéis Compras/Cotações da VPS** e **Apps Script "CRM Vendas"** | K4-05, K2-06; FA-26, FA-28 |
| Correções K4-09: chave PIX (Singu `pix_accounts`), homologação de fornecedor e de transportadora já no Singu → [PARCIAL] "ligar, não construir"; crédito com fornecedor fica no Supply | K4-09; migrations Singu conferidas |
| Bitrix24: 139 chamadas ao n8n, 54 BizProc apagados, 0 gatilhos | ROBOS-RESUMO §2 |
| Itens E11 Parte 6: Task Gifts não é sistema de tarefas; Hello herda telefonia (5 linhas, 1.768 ligações, 914 gravadas) e cria lead no Bitrix (`bitrix-api/index.ts:137-139`, conferido); Fast agenda 50 máquinas; pontes Bitrix (Finance, Loggi/Lalamove, DP, Zapp) | MUDANCAS-E11 §5 |
| Decisão da chave PIX nas fichas Singu e Finance | mensagem do coordenador |

## 4. Parte 7 (`B-MATRIZ-DE-INTEGRACOES.md`)

| Mudança | Origem |
|---|---|
| Eventos **46 `tarefa.*`** ([PARCIAL]) e **47 `acesso.*`** ([A CONSTRUIR]); 39 ganha `funcionario.ausencia` e liga a `acesso.*`; 16/17 com PRs Supply #865 e Finance #772 e nome `pagamento.efetuado`; 44 com `fornecedor.chave_pix.bloqueada`, dono Singu e cópia no Finance | anexos tarefas §2.3/§2.4.3, acessos §4.6, RB-161/174; coordenador |
| **Placar recalculado:** 47 eventos = 1 [CONSTRUÍDO] · 1 [CONSTRUÍDO, SEM TESTE] · 15 [PARCIAL] · 2 [DEFEITO] · 28 [A CONSTRUIR] (v1.2: 45 = 1/1/14/2/27) | — |
| **§3-A contrato único** (CH-11 com 0 arquivos; filas por destino; envelope v2 ausente; compra em dobro; herdeiro RB-004) | FA-18 |
| **§3-B webhooks sem autenticação** → requisito de assinatura em todo herdeiro (DEC-18 para o legado) | FA-27, FA-09, K4-03; 8B.6 |
| **§1-A** achados Bitrix/conversas: lead só de ligação de entrada; Zapp/Hello → Bitrix [DEFEITO]; PIX - Validacao; SPA errada; tarefa no próximo sistema; Champions→Supply sem valor; Supply apaga grupo; compra em dobro; Design→Fast; Supply marca pago; botão do Gifts; homologação no Singu; painéis/Apps Script | MUDANCAS-E11 §5 Parte 7; K4-09 |
| Linha Singu → Finance (PIX) corrigida (`pix_accounts` existe) | K4-09 |
| Resumo: itens 8, 10 e 11 | — |

## 5. Não aplicado (e por quê)

- Partes 3, 4, 5, 9, 10 dos "PARA OUTROS CAPÍTULOS" do E11: não são meus arquivos.
- "Corrigir o PIX - Validacao" e "pôr assinatura nos webhooks do n8n" (E11 Parte 9): contra a orientação do dono (não consertar o legado) — virou requisito de herdeiro e DEC-18.
- Coluna "Segredos" por fluxo no inventário: não repetida (está no §8B.10, texto integral dos relatórios); contagem "≈226 com segredo" é automática da coluna — conferir no relatório de origem.
- Cartões RB por fluxo: quando o anexo RB liga um grupo de fluxos a uma faixa de cartões, a linha lista a faixa inteira (ex.: RB-008..016).
- Códigos `D2–D4`, `D-1`, `D48` pré-existentes no catálogo (linhas de outros editores: ADR do Zapp e "dia anterior"): não mexidos.
- `MUDANCAS-E12.md` (robôs das telas): não existia quando escrevi; os robôs entraram pelos `bx2/ROBOS`.

---

## MUDANÇAS — E16 (versão 1.3, 06/12/2026)

Arquivos do E16: `capitulos/10-DECISOES-E-GLOSSARIO.md`, `capitulos/00-CAPA-E-VISAO-GERAL.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md` e os novos `capitulos/LEIA-PRIMEIRO-AGENTES-IA.md` e `capitulos/indice-maquina.json` (gerado por `validacao/e16/gera_indice.py`, validado com `python3 -m json.tool`).
Estado das PRs conferido com `gh pr list/view` em 06/12/2026 22:44 UTC (só leitura). Leitura de código só em `origin/main` (Zapp `docs/contexto/regras/manual/regras.md`, `voice_command_logs_lgpd.sql`, `supabase/config.toml` de cada repo).

## 1. Parte 10 — aplicado

| Onde | Antes → depois | Origem |
|---|---|---|
| Cabeçalho "Como ler os códigos" | só DD/plano-D/RN → + faixa DD-88..120 da v1.3 e o código **DEC-nn** (01–05 aprovadas) | BRIEF-V1.3; anexo do plano §4; BRIEF-EXECUCAO |
| 10.1 DD-17 | + DEC-03 (Bling com 3 contas; 4 emitentes na SPA 1790 = NÃO VERIFICADO; `bling-proxy/index.ts:807` [DEFEITO]) | DEC-03; E11 pergunta 3 |
| 10.1 DD-41 | + Singu #557 mesclada, #561 aberta; teto "por closer" (FA-49) | gh; FA-49 |
| 10.1 DD-43 | + sem teto explícito; `pix_accounts` já existe (FA-14); Finance #772 e Supply #865 abertas; travas T1–T9 | brief; FA-14; gh |
| 10.1 DD-45 | "merge NÃO VERIFICADO" → #3714 mesclada 22:09 UTC e aplicada (prova do brief); 0 mensagens apagadas | gh; corpo da #3714; BRIEF-V1.3 |
| 10.1 novas | **DD-88** (com todos os complementos: quem vê onde, 3 quadros do Finance, manuseio próprio no Fast, Zapp "Minhas tarefas", promo-tarefas/DEC-01, robôs, travas, Task Gifts), **DD-89** (DEC-02 feriados; DP #1045), **DD-90** (não consertar legado), **DD-91** (cards de teste), **DD-92** (SPAs antiga + 2.0 somam), **DD-93** (regras do Zapp de 03/11–13/11 e 07/10–25/10), **DD-94** (decisões comerciais/operacionais da FA-50), **DD-118** (vale 30% aplicado, DP #1042; pendências viram RB-226/227 — pedido do coordenador) | anexos de tarefas, automação, plano; regras.md do Zapp; FA-47; FA-50; mensagem do coordenador |
| 10.1 **DD-120** (pedido do coordenador) | chave PIX do fornecedor: dono Singu (RB-015, `pix_accounts`); Finance com cópia de leitura `fornecedor_chaves_pix` (#772) alimentada por `fornecedor.chave_pix.validada/bloqueada`; até o RB-015 a validação fica no Finance e migra; resolve MUDANCAS-E17 linhas 50/57 | mensagem do coordenador; MUDANCAS-E17 |
| 10.2 DD-23 | + lista completa da rotação (FA §6 bloco 2) e segredos por fluxo (N1–N5 §5); DEC-17 | FA §6; N8N |
| 10.2 DD-55 | + regras reais dos 9 fluxos "Campeonato" (diária só ao 1º, ativação R$ 100 > R$ 5 mil, semanal, fim de mês, Série B, bolão, corte 17:50, prêmio 18:00, ranking sem nome) | N8N-N5 §3 R1–R3, §4; N8N-N3 R-N3-04 |
| 10.2 DD-79 | marcada "SLA DECIDIDO em 03/11; só CSAT pendente" | regras.md §4.1/§8 |
| 10.2.6 nova | DEC-06..DEC-19 com recomendação, cartões, DD que fecham e nº da pergunta E11 (as 13 perguntas do Bitrix ficaram mapeadas) | anexo do plano §4; MUDANCAS-E11 §5 |
| 10.2.7 nova | DD-95..DD-99 (acessos §6 + aprovar o desenho) e **DD-119** (SDR edita cadastro de outro vendedor — pedido do coordenador) | anexo de acessos §0, §2.6, §4, §6; ACESSOS-TELAS; MUDANCAS-E12 |
| 10.2.8 nova | DD-100 (prazo da 1ª peça e da O.S. no Fast); mapa das 5 decisões do anexo de automação | anexo de automação §5 |
| 10.2.9 nova | DD-101 (voz do Zapp), DD-102 (vale dia 12 × 14 e teto), DD-103 (telefonia), DD-104 (cookie/raspagem) | `voice_command_logs_lgpd.sql:59-67`; N8N-N3 285/R-N3-03; K3-11; N8N-N5 §4.5; FA §6 |
| 10.2.10 nova | DD-105..DD-117 (repos públicos, contador RR/SP e DIFAL, WhatsApp num fio, LGPD encarregado, dono único, reabrir DD-06/plano-D19, venda conjunta, rateio do frete, catálogo 98%, superadas, dúvidas do Zapp, cópias do legado, contas/rotinas/pré-aprovação) | FA-02, 11, 12, 14, 25, 33, 39, 43, 46–53, 55; regras.md §9 |
| 10.3 | DD-11, DD-27 (DEC-05/DEC-04), DD-26 e DD-30 (DEC-04, pendência ao contador), DD-29 (DD-48) marcadas; parágrafo de estado | DEC-04/05; DD-48 |
| 10.3.1 | + RN-18 × plano-D16 resolvido; destino da O.S.; NF automática (condição cumprida); sem teto; RN-12 superada (DIV-G06); vale 40→30%; SLA do Zapp | E11 §5; anexo de automação §5; DP #1042 |
| 10.3.2 | + cadência D+1/3/5; 8 divergências do B2 §5; campeonato por e-mail/bot; NF apagada no n8n; vale no n8n | FA-50; BX-B2 §5; N8N-N5 §4; N8N-N3 |
| Glossário | + 30 termos (promo-tarefas, WorkItem, quadro, robô, gatilho, trava e famílias T/D/F/C/K/O, 2ª aprovação, modo ensaio, legado, herdeiro, "Legado ensina", cartão RB, onda, lote de migrations, DEC, FA, códigos K/C/N/B/V/E, alçada de pagamento, homologação, Central de Acessos/promo-acessos, papel/nível, NEG, `acesso_pode`, quebrar o vidro, SPA antiga/2.0, modelo de etapa, Booking, Fale Fácil, outbox/inbox, malha); "Robô / BizProc" e "Alçada" ajustados | anexos novos |

## 2. Capa — aplicado
Versão 1.2 → **1.3** com "o que mudou" (5 itens); link aos registros 1.2/1.3; entrada para agentes (LEIA-PRIMEIRO + JSON); lista de anexos com os 6 novos; item 16 (guia) e 17 (`fontes/`, convenção = espelho de `validacao/`, lista completa e o que não se publica); tabela de códigos + DEC/RB/FA/P; "Como ler" + 2 linhas; **Task Gifts** corrigido para "gamificação, não é sistema de tarefas" (E11 Parte 6; DD-88; TG-01).

## 3. Cobertura — aplicado
§1 + 4 linhas (N1–N5, B1–B3, telas, K1–K6); §6 e §7 com aviso "superado na v1.3"; **§10 novo**: tabela de 20 leituras (V, COB-C1..C6, N1..N5, B1..B3, telas de robôs, telas de acessos, pesquisa de acessos, K1..K6, repositórios, PRs), §10.2 o que ficou de fora e por quê (12 linhas), §10.3 contas de conferência (305 fluxos; 457/458 funis; etapas 3.227 × 3.228, diferença de 1 não reconciliada).

## 4. Arquivos novos
- `LEIA-PRIMEIRO-AGENTES-IA.md`: ecossistema em 15 linhas; regras permanentes; mapa de capítulos, anexos e fontes; tabela de 20 famílias de códigos; estado da execução (15 PRs com link e estado); próximos cartões (Onda 0 e 1); o que nunca fazer; como validar.
- `indice-maquina.json`: 29 sistemas (repo + `project_id` do `config.toml`, sem chaves; dono de quais dados), 139 decisões (120 DD + 19 DEC, com status e data), **228 cartões** (onda, flags do dono, dependências), 56 FA (gravidade, grupo A–I), 47 eventos (origem, destinos, marca; a Parte 7 §3 cresceu durante a edição), 238+ arquivos publicados. Script: `validacao/e16/gera_indice.py` (rodar com `python3 -I`).

## 5. Não aplicado / atenção
- **Plano passou de 224 para 228 cartões durante a edição** (RB-225 a RB-228, outro editor): contagens ajustadas nos meus arquivos; o resto do plano não é meu.
- **`project_id` de alguns repos diverge do `AGENTS.md`** (ex.: Zapp V2: config `tnnnlkbymytvtqngbbqh`, que é o banco oficial pela #3714; Supply, Loggi, Lalamove, Estoki, Multiplixe citam outros refs no AGENTS.md). O JSON diz "conferir no AGENTS.md, que vence"; não resolvi a divergência.
- **Prova da aplicação da #3714** (0 jobs, 36.500, ledger) veio do brief; não refiz a consulta ao banco.
- **Deploy do DP #1042** ("em produção", segundo o coordenador): NÃO VERIFICADO por mim.
- **Pasta `fontes/` e `anexos/REGISTRO-DE-MUDANCAS-1.3.md`** são citados como publicados; dependem do script de montagem da v1.3 (o `montar-v1.2.sh` não copia anexos novos nem `fontes/`: o `fix()` precisa das regras `capitulos/anexo-X.md → anexos/X.md` para os 6 anexos novos, e LEIA-PRIMEIRO/JSON vão para a raiz).
- **Códigos de trava D1–D14 e K1–K3** colidem com plano-Dnn e com a análise K1–K6; não renomeei (são do anexo de automação, de outro editor) — registrei o aviso no glossário e no guia.
- **Recomendações novas da engenharia sem fonte do dono** (marcadas como recomendação): DD-100 (prazos), DD-101, DD-102 (dia 14/15), DD-109 (treinamento no Multiplixe), DD-111, DD-112 (rateio por peso), DD-115.
- "Reativação 45 dias antes" (FA-50): objeto do prazo NÃO VERIFICADO.
- Divergência 10 × 12 contas paradas no anexo de acessos (§6 × §0): registrada na DD-98, não reconciliada.

---

## MUDANÇAS — E17 (v1.3 do Manual, 06/12/2026)

Escopo: `capitulos/anexo-AUTOMACAO-POR-ETAPA.md`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md`, `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md`.
Fontes: `validacao/MUDANCAS-E12.md` §4 e §5; `validacao/bx2/VALIDACAO-TELAS.md` (V-nn); `validacao/bx2/ROBOS/ROBOS-RESUMO.md`; `validacao/n8n/N8N-N3.md` #219; `gh pr view` DP #1042 (MERGED 2026-12-06 22:28 UTC), Finance #772 (OPEN), Finance #750 (OPEN); `git show`/`git grep` em `origin/main` de Departamento_Pessoal_V3 (7015b6d7c2) e Promo_Finance_V2 (7c57321d3).
Cópia dos 4 arquivos antes da edição: `~/projetos/_tmp/claude/e17/`.

## 1. Frases antigas corrigidas (MUDANCAS-E12 §4)

| Arquivo:linha (antes) | Antes | Agora | Origem |
|---|---|---|---|
| `anexo-AUTOMACAO-POR-ETAPA.md:364` (Design, "Aprovação coordenador") | "robô da 1114 (19 tarefas abertas)" | robô 1734 só move para a aprovação do coordenador; nenhum robô de Artes cria tarefa; as 19 tarefas de 11/2025 vieram de robô que não existe mais; a única tarefa de robô no CRM é "Executar Triagem" (1478) | V-04, V-05 |
| `anexo-AUTOMACAO-POR-ETAPA.md:445` ("Aguardando NF") | "robôs 1148/1238" | 1202/1242 pedem a NF ao n8n (1202 na URL de teste `webhook-test/nfe-bling`); 1206/1246 avisam 1506 e 1230; 1148/1238 só gravam "frete PRÓPRIO" e não criam boleto | V-21 |
| `anexo-AUTOMACAO-POR-ETAPA.md:501` ("NF emitida") | "robôs 1148/1238" | 1206/1246 (aviso de NF emitida); emissão 1202/1242; 1148/1238 só gravam frete | V-21 |
| `anexo-AUTOMACAO-POR-ETAPA.md:464` (Lalamove) | "os 11 robôs da corrida" | 16 etapas com robô: 11 no funil 730 + 5 no 876 | V-19 |
| `anexo-AUTOMACAO-POR-ETAPA.md:474` ("Validar chave") | "4764/4766, robô 2028" | robô 2028 (só após aprovação) → n8n "PIX - Validacao" (`pix-validar`) → o n8n inicia 4764 (chave nova) ou 4766 (bloqueada); nenhum robô chama 4764/4766 | V-13, V-37; N8N-N3 #219 |
| `anexo-AUTOMACAO-POR-ETAPA.md:45` (G6) — acréscimo | "21 chamadas" | 21 nos BizProc + 118 nos robôs de etapa (17 para URL de teste) | V-25, V-34 |
| `anexo-TAREFAS-KANBAN-CALENDARIO.md:365` | "Revisão de Layout" (robô da SPA 1114) | tarefa do desenho do dono; no Bitrix nenhum robô a cria; únicas atividades de robô: tarefa 1478 "Executar Triagem", aprovações 1270/1272, revisão 1534 | V-04, V-05, V-35 |
| `08-BITRIX24-DE-PARA.md:75` | tarefas de robô "ex.: Revisão de Layout, Confirmar o Recebimento, aprovação de pagamento" | só 4: 1478 "Executar Triagem", 1270/1272 aprovação, 1534 revisão; nenhum robô cria "Revisão de Layout" | V-05, V-35 |
| `08-BITRIX24-DE-PARA.md:140` (tabela 8.5) | robôs só pela API/tela de 27/11; 4 confirmados; Orçamento SEM PROVA | inventário das telas (abaixo); Orçamento confirmado (V-03); 1502 com 1530/1534/1538; Lalamove 16 etapas | V-03, V-19, V-20, V-24, V-27..V-35 |
| `anexo-PLANO-REPLICACAO-BITRIX.md:135` (RB-065) — acréscimo, mesma frase antiga | "Revisão de Layout" (robô da 1114) | desenho do dono; nenhum robô a cria no Bitrix | V-04, V-05 |

## 2. Números do resumo do cap. 08 atualizados (inventário das telas, 06/12/2026)

Aplicado na nota de fonte (l.9), em "Totais" (l.25), na chamada ao n8n (l.126), na linha da tabela 8.5 (l.140) e no resumo 8.6 (l.153 + bullet novo "Cadeias quebradas no 2º passo"):

- 457 telas de automação abertas (458 funis na lista; 456 pela API) — V-29.
- 246 etapas com automação em 107 funis (230 modelos com 1.620 ações, 13 desligadas, + 16 etapas com robôs simples); 350 funis sem nada — VALIDACAO-TELAS item 1; ROBOS-RESUMO l.20.
- 0 gatilhos (`TRIGGERS = []` nas 457) — V-28.
- 118 chamadas ao n8n nos robôs (80 `n8n.atomicabr…/webhook`, 21 `webhook.atomicabr…/webhook`, 17 `webhook-test`) + 21 nos BizProc — V-25, V-34.
- 54 BizProc apagados ainda chamados (181 chamadas em 61 modelos) — VALIDACAO-TELAS item 3, V-33.
- 73 BizProc manuais do CRM: 6 iniciados por outro BizProc, 2 (4764/4766) pelo n8n, 65 só se alguém clicar; nenhum robô chama BizProc "(Claude)" — V-31; N8N-N3 #219.
- Expedição Entradas: 1530, 1534, 1538 (corrige "de Expedição Entradas em diante nenhum robô passa o cartão adiante"; também 2400 e 3056/2376/3278/4312) — V-20, V-22.
- 6 robôs de aplicativo removido não rodam (1550, 1806, 1316, 1320 ×2, 1324) — V-24.

## 3. Plano de replicação: 4 cartões novos e totais

| Cartão | Onda · faixa | Tam. | DDL | Origem |
|---|---|---|---|---|
| RB-225 LO — modal sugerido pelo fornecedor (robô 2440 → Loggi) | Onda 4 · linha logo depois do RB-084; na faixa LO depois do 089 (depende de RB-083, 084, 089) | P | sim | MUDANCAS-E12 §5; V-12 |
| RB-226 DP — aprovação do vale só com papel Financeiro (RN-15) | Onda 7 · DP 178 → 226 → 227 | P | sim | DP PR #1042 "Divergências vistas"; DD-118 (a); `DP:src/pages/DescontosPage.tsx:118-130` |
| RB-227 DP — índice único colaborador+competência em `adiantamentos_salariais` (migration, chama o dono) | Onda 7 | P | sim | DP PR #1042; DD-118 (b); `DP:supabase/functions/adiantamento-salarial/index.ts:112-125` |
| RB-228 FI — ligar `TransferenciaPixDialog` à trava da #772 + telas de chave PIX e de papéis de alçada, depois da #750 | Onda 1 · FI 016 → 228 → 017 | M | não (migration é a da #772) | Finance PR #772 "Não verificado"; `FI:src/components/asaas/TransferenciaPixDialog.tsx:38-53` |

Totais (recontados por script sobre as linhas `| RB-`): **224 → 228 cartões; ≈ 120 → ≈ 121,25 unidades; DDL 168 → 171**. Onda 1: 19 → 20 (11,50 → 12,00); Onda 4: 42 → 43 (25,25 → 25,50; DDL 40 → 41); Onda 7: 34 → 36 (15,25 → 15,75; DDL 30 → 32); % da Onda 3 reajustado 15% → 14%. Lotes de migration (~48) não mudam: LO na Onda 4 e DP na Onda 7 já tinham lote.

Também atualizados no plano: resumo §0 itens 1, 4, 5, 6 (PRs DP #1042, Finance #772 e #750), 9; faixas das Ondas 1, 4 e 7; corte por área (§3: Logística +225, Financeiro +228, RH/DP +226/227); §5 tabela e "contra 171 PRs"; §9 linha "Acréscimos da v1.3". Notas de andamento: RB-010 e RB-016 ("em andamento: Finance #772"), RB-178 ("teto 30% feito pela DP #1042").

## 4. Não aplicado / pendências

- **Divergência achada (não resolvida, só registrada em RB-016 e RB-228):** a Finance PR #772 guarda a chave PIX do fornecedor no Finance (`fornecedor_chaves_pix`), enquanto o RB-015 do plano (e a fonte da verdade "fornecedor = Singu") põe a chave na ficha do Singu. Decide o coordenador/dono antes do merge da #772.
- "Vale 30% já em produção": a PR #1042 está MERGED (gh); o deploy da edge não foi conferido por E17 — NÃO VERIFICADO (mesma ressalva da DD-118).
- Papel exigido hoje pela policy de UPDATE de `adiantamentos_salariais`: NÃO VERIFICADO (a tela atualiza direto; RB-226 cobre).
- `08-BITRIX24-DE-PARA.md:15` (diagrama) mantém "Orçamento 'Revisão de Layout'": é nome de etapa do Orçamento, não tarefa de robô — correto.

## 5. Próximos passos

1. Decidir onde fica o cadastro da chave PIX do fornecedor (Finance pela #772 × Singu pelo RB-015) antes de mergear a #772 — dono/coordenador · `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` RB-015/016/228.
2. Conferir o deploy da edge `adiantamento-salarial` do DP com o teto 30% (log ou chamada de teste) e marcar a DD-118 como verificada · `capitulos/10-DECISOES-E-GLOSSARIO.md` DD-118.
3. Levar os números das telas (246/107/457, 1.620 ações, 54 apagados, 65 manuais) aos demais capítulos que ainda citam "20 robôs em 14 funis" ou "21 chamadas ao n8n" — `grep -rn "20 robôs\|21 chamadas" capitulos/`.

---

## MUDANCAS-F1 — correções da revisão final em `03-JORNADA-DO-PEDIDO.md` e `09-ESTADO-REAL-E-PLANO.md` (06/12/2026)

Editor: F1. Brief: `revisao/BRIEF-CORRECAO.md`. Estados de PR conferidos com `gh pr view` às 23:32 UTC de 06/12/2026
(promo-tarefas #1–#4 MERGED 22:39/22:49/22:55/22:58; Gifts #4523 CLOSED 23:23:49Z, tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830`
e `arquivo/2026-12-06/pr4523-head-final` existem no GitHub; Finance #777 OPEN; #770 CLOSED 20:10:56Z; #750/#776 OPEN; Zapp #3714 MERGED 22:09:31Z;
#3709/#3713 OPEN com o alerta da 058; Singu #561/#562 OPEN). Cópias antes da edição: `~/projetos/_tmp/claude/f1/03.bak`, `09.bak`.
Linhas abaixo = linha atual no arquivo editado (03 manteve o número de linhas; 09 cresceu ~14 linhas na 9.7).

## R1 (ordens do dono)

| Achado | Resultado | Onde |
|---|---|---|
| R1-02 | APLICADO | 09:272 (alerta da #3709 cita `lgpd-purge-voice-logs` e a DD-101; acrescida a #3713) |
| R1-05 | APLICADO | 03:212, 213, 244, 351, 365, 1499 (texto do dono: 2º 50% depois da triagem aprovada no Estoki, DD-48 decidida 06/12); 09:277 (tirado "DD-48" dos pendentes) |
| R1-08 | APLICADO na parte do cap. 9 | P4 na 9.8 linha FA-53 ("parado desde 05/12/2026 17:36"); P9 na linha da #772 (papéis Clarkson/Danila); P10 na "Leitura para o dono" da 9.7; P11 na linha da #4529 (`QUOTE_SYNC_API_KEY`, `external_seller_map`). A subseção nova da 10.2 é do editor da Parte 10 |
| R1-09 | APLICADO (com estado novo) | 9.7: linha nova da Gifts #4523 — **FECHADA** 23:23 UTC, com as 2 tags (o R1 a viu aberta) |
| R1-10 | APLICADO | 03:153 (2 vezes), 03:171 ("PR em andamento" → #3714 mesclada e aplicada); FA-45 marcada "RESOLVIDO" em 03:674, 2501 e também 2631 |
| R1-12, R1-13, R1-24 | NÃO APLICÁVEL aqui (09 só citado como evidência); por coerência, 09 9.3 C5 e 9.5 (Design) deixam de dizer "depende da DD-11" → DEC-05 aprovada, leitura a confirmar no RB-068 |
| R1-14 | APLICADO no cap. 3 | 03:170 (P11): nota de pendência com a recomendação do coordenador (Zapp é a tela; e-mail pela conta Gmail do vendedor integrada ao Zapp; Fuxico rastreia; confirmar). O registro na 10.3 é do editor da Parte 10 (sem número DD, para não colidir) |
| R1-15 | APLICADO como pendência | 03:150 (teto de 100: recomendação 100 por semana por closer; confirmar, Parte 10.3); 09, 9.7 linha da #561 |
| R1-16 | APLICADO | 03:196 ("coordenadora financeira (Danila Silva; no Bitrix "Diretora - Financeiro")"), 03:1372 |
| R1-18 | APLICADO | 03:151 (180 dias riscado: recusado pelo dono, "todos aptos", FA-46, DD-93 c) |
| R1-30 | APLICADO | 03:1465 (videochamada ao Compras, recomendação da DEC-19, pendente) |
| Demais R1 | NÃO APLICÁVEL | não caem nos arquivos do F1 |

## R2 (consistência)

| Achado | Resultado | Onde |
|---|---|---|
| R2-01 | APLICADO | mesmo que R1-05 |
| R2-02 | APLICADO (parte do 03) | 03:674, 2501, 2631 |
| R2-04 | APLICADO | 09:272, 09:362 (9.6), 9.7 linhas #3709 e #3713 (nova), 9.8 FA-45 ("vigiar #3709 e #3713") |
| R2-06 | JÁ ESTAVA no 09 (09 só evidência) |
| R2-07 | APLICADO | 09:26-27 (47 eventos: 1/1/15/2/28) |
| R2-08 | APLICADO | 09:40 e 09:130 (228 cartões); tabela de ondas (20/18, 43/41, 36/32; unidades 12 / 25,5 / 15,75; % da Onda 3 = 14% como o anexo §5); total 228 (171), ≈ 121 unidades (121,25); lotes "48 para 171" com nota de que RB-225 (Loggi onda 4) e RB-226/227 (DP onda 7) caem em lotes que já existiam; DP onda 7 = 16, Loggi onda 4 = 10; 03:391 ("150 dos 224 cartões RB da v1.2") |
| R2-09 | APLICADO | 03:199, 03:1205; 09:54, 09:286 (9.5 Champions), 09:383 (governança); 9.7 linha #1079/#776/#750 com o aviso das 2 funções para o mesmo evento |
| R2-10 | APLICADO | 09:32-38 (promo-tarefas #1–#4, RB-001/003/004); 9.7: 3 linhas novas (#2, #3, #4) |
| R2-15 | APLICADO | 03:196, 03:212 (1ª menção do Clarkson com o cargo do Bitrix), 03:1153, 03:1372 |
| R2-16, R2-21, R2-23, R2-27, R2-29 | NÃO APLICÁVEL | 03/09 só citados como evidência |
| R2-17 | APLICADO (com estado novo) | 9.7 linha #4523 FECHADA |
| R2-26 | APLICADO | 9.7: cabeçalho diz "retrato às 23:32 UTC" e todas as colunas CI atualizadas; 09:74 e 9.3 C1 (#4529: 9 ok, 3 pendentes, 0 falha) |
| R2-28 | APLICADO | 09:32-38 e 9.7 (linha nova Singu #562) |
| R2-30 | APLICADO | aviso no início do bloco "Plano da v1.2" (09:247-248) |

## R3 (provas no código)

| Achado | Resultado | Onde |
|---|---|---|
| R3-03 | APLICADO | 03:1721 e 03:2526 → [PARCIAL]; a linha do `USER_REQUESTED` é **:1018** na origin/main `a7078c86` (o R3 dizia :1017) |
| R3-04 | APLICADO | 03:1720 (arquivos `cancel-204.test.ts` e `priority-fee.test.ts` conferidos na origin/main) |
| R3-05 | APLICADO | 03:1086 e também 03:1081 (mesmo erro `/credito`); rota `/clientes/analise-credito` conferida em `financeiroRoutes.tsx:175` |
| R3-06 | APLICADO | 03:166 (migration `20260426102150_…sql:16-25` conferida) |
| R3-12 | APLICADO | 03:166 (`useQuoteBuilderState.ts:768` conferido) |
| C096/C097 (03:2660) | NÃO APLICADO | veredito só automático ("palavra-chave não achada"), sem erro apontado |

## R4 (segurança e guia IA)

| Achado | Resultado | Onde |
|---|---|---|
| R4-07 (nota sobre 09:26) | APLICADO | via R2-07 |
| R4-10 | APLICADO na fonte do 03 | 03:387 (`gera_311.py`), 03:161 (`quote-templates.json`), 03:137 (`stages*.txt`) como "não publicado — na pasta de trabalho `~/projetos/_tmp/claude/manual/validacao/…`". **Depende** do ajuste do `fix()` do `montar-v1.3.sh` (troca de volta `…/manual/fontes/` → `…/manual/validacao/`), que não é arquivo do F1 |

## Resoluções do coordenador

| Item | Resultado |
|---|---|
| Cargos Danila/Clarkson | APLICADO no 03 (196, 212, 1153, 1372); 09 já usava "analista/coordenadora financeira"; 9.7 #772 cita os nomes |
| DD-48 decidida | APLICADO (03 e 09) |
| DD-101 (voz para sempre) | APLICADO nos alertas da 058 (09:272, 362, 9.7) |
| DD-102 | NÃO APLICÁVEL (03/09 não falam do dia do vale) |
| DEC-01..05 | JÁ ESTAVA (9.4); 9.3 C5 e 9.5 ajustados para DEC-05 |
| DD-120 | APLICADO (09:277 e 9.7 #772: divergência da chave resolvida — dono Singu, cópia de leitura no Finance) |
| Limpeza 730 / #3709 / #3713 | APLICADO ("NÃO mesclar a 058 com esses jobs" nas linhas das duas PRs) |
| Gifts #4523 | APLICADO (FECHADA + tags) |
| promo-tarefas #1–#4, Finance #777 | APLICADO (09:32-38, 9.4 lotes Finance, 9.4 "onde entram", 9.7) |
| Totais 47 / 228 / 171 / ≈121,25 | APLICADO |
| R1-14, R1-15, P9, P10, P11, P4 | refletidos no 03/09 como pendência com recomendação; o registro formal na 10.2/10.3 é do editor da Parte 10 |
| DD-90 (não consertar legado) | APLICADO em 09:335-336 (n8n: "passar para credenciais do n8n" e "exigir segredo antes de herdar" → requisito do herdeiro, RB-004; risco até o corte = DEC-18) |
| DD-91 (cartões de teste) | JÁ ESTAVA (09:209; 03:417); nenhuma frase "contagens provam uso" no 03/09 |

## Riscos e pendências do F1

- A seção 3.11 do cap. 3 é gerada por `validacao/e13/gera_311.py`; as edições de FA-45 (03:674, 2501, 2631), da regra 24 (03:1499) e das travas C5 (03:1720-1721, 2526) se perdem se alguém regenerar a seção sem corrigir as extrações.
- 03:150 ainda diz que o motor do Singu "não tem as 20 protegidas" — escrito antes do merge da Singu #557 (22:25 UTC); não estava nos relatórios, não foi mexido.

---

## MUDANCAS-F2 — correções da revisão final (06/12/2026)

Editor: F2. Arquivos: `capitulos/02-FONTES-DA-VERDADE.md`, `04-DEPARTAMENTOS.md`, `05-COLABORADORES.md`, `A-CATALOGO-DE-SISTEMAS.md`, `B-MATRIZ-DE-INTEGRACOES.md`.
Estados de PR conferidos com `gh pr view` em 06/12/2026 (noite): promo-tarefas #1–#4 MERGED (22:39/22:49/22:55/22:58 UTC); Finance #777, #772, #768, #750, #776 OPEN; Finance #770 CLOSED 20:10 UTC; Zapp #3714 MERGED 22:09 UTC; Zapp #3709 e #3713 OPEN; Gifts #4523 CLOSED 23:23 UTC; Gifts #4529 OPEN; Champions #1079 OPEN; DP #1045 e #1038 OPEN; Supply #865 OPEN; Singu #561 OPEN. `promo-tarefas` origin/main `6090035`, VERSION 0.3.1.

## Achados dos relatórios

| Achado | Resultado | Onde |
|---|---|---|
| R1-02 | APLICADO (parte do catálogo) | A:780 — alerta da #3709 e #3713: a 058 religaria `lgpd-purge-talkx-dados` e `lgpd-purge-voice-logs`; DD-101, não mesclar. 09 e LEIA-PRIMEIRO são de outro editor |
| R1-04 | APLICADO | 04 vale (dia 14 pede, dia 15 paga, DD-102; quem valida = coordenadora financeira); 05:129; 04:493 "dia 14 pedido, dia 15 pagamento"; 05:57. RB-178 é de outro editor |
| R1-05 / R2-01 | APLICADO | 04:297, 494, 513; 05:96, 157; A:1344 — DD-48 decidida (2º 50% depois da triagem aprovada no Estoki) |
| R1-08 | NÃO APLICADO (10.2 é do cap. 10) | complemento nos meus arquivos: P11 (`QUOTE_SYNC_API_KEY`, `external_seller_map`) em 04 tabela de PRs, A:238, B:623 |
| R1-09 | APLICADO (complemento) | a #4523 já está FECHADA (23:23 UTC, tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` e `…/pr4523-head-final`): 04 tabela de PRs, A:238, B:623 |
| R1-10 | APLICADO | 02:22, 02:82, A:662, A:756, B:607 — "(PR em andamento)" → #3714 mesclada 22:09 UTC e aplicada (0 rotinas `lgpd-*`, prazos 36.500 dias). Linhas do 03 e anexos: outros editores |
| R1-15 | APLICADO (complemento) | 04:234 — não corrigir a DD-41 por conta própria; recomendação 100 por semana por closer, o dono confirma na 10.3; B:612 idem |
| R1-16 / R2-15 | APLICADO | Danila = coordenadora financeira, Clarkson = analista financeiro, com o cargo do Bitrix entre parênteses: 05:18, 57, 120, 129, 234; 04:122, 124, 289, 465, 473, 493, 501, 514 (2×), 545, 1067 |
| R1-17 | APLICADO | 04:527 (RH "Task Gifts · pontos"), 04:536 e 05:56 (lista semanal → mini módulo do sistema do time + "Minhas tarefas" do Zapp, DD-88), 05:74 |
| R1-18 | APLICADO | A:702 — "180 dias" riscado: recusado pelo dono, "todos aptos" (ADR-007, FA-46), revogado nunca recebe (DD-93 c). 04:530/549: JÁ ESTAVA |
| R1-22 | APLICADO | A:393 "rodízio dos ex-clientes (DD-41)"; 04:1136 R-N3-05 "superada pela DD-41" |
| R1-25 | APLICADO | A ficha promo-tarefas: `tarefas_meu_colaborador_id()` (README:51, sql:46) |
| R1-30 | NÃO APLICADO | só no 03 (fora do meu escopo) |
| R2-07 | APLICADO | B:561 "47 avisos" (B:621-623 JÁ ESTAVA com 47) |
| R2-08 | APLICADO | A:2980 "228 cartões"; 04:5 "RB-001..228"; fichas do catálogo ganharam RB-225 (Loggi), RB-226/227 (DP), RB-228 (Finance) com contagem por onda e DDL |
| R2-09 | APLICADO | A:186, 1649, 1670, 1704; B:20, 153, 583; 04:143, 477 — #770 fechada; #750 (`receber-venda-aprovada`) × #776 (`receber-venda`), escolher uma antes de mesclar |
| R2-10 | APLICADO | 02:37; 04:80 e tabela de PRs; A:64, ficha promo-tarefas (PR #3, #4, versão 0.3.1) e 12 linhas "PR #1 e #2" → "#1 a #4" |
| R2-13 | NÃO APLICADO | é do `montar-v1.3.sh` |
| R2-14 | APLICADO | 04:946 "[DEFEITO] (se o nó for alcançado)"; 04:985 "[DEFEITO] (provável — NÃO VERIFICADO em execução)" |
| R2-22 | APLICADO | 04:118 "robô 1202 da SPA 1474 NF" |
| R4-07 | JÁ ESTAVA | B já dizia 47; o erro é do LEIA-PRIMEIRO |
| R4-10 | APLICADO (texto) | 05:5 e 04:5 sem caminho `validacao/bx/…` publicável; ajuste do script `fix()` é de outro editor |
| R4-11 | APLICADO | 05:5 "cópia crua só na pasta de trabalho, não publicada (dado pessoal)"; 04:5 idem |
| R4-26 | NÃO APLICADO | a correção é a regra do LEIA-PRIMEIRO; os e-mails funcionais de A e B ficam |
| R3-01 | APLICADO | B:728 Fator X `bitrix24-webhook` → [PARCIAL] (`:302-345`) |
| R3-02 | APLICADO | A:819 barra de chamada ativa → [CONSTRUÍDO] (`Hello_V3/…/ActiveCallBar.tsx:58-60`) |
| R3-05 | APLICADO | 05:119 `/credito` → `/clientes/analise-credito` |
| R3-07 | APLICADO | A:718, 2591, 2593 (linhas do `datahub-query`) |
| R3-08 | APLICADO | B:117 |
| R3-09 | APLICADO | B:366 |
| R3-10 | APLICADO | A:593, B:201 |
| R3-11 | APLICADO | A:1285 "alerta de conflito, não impede" |
| R3-13 | APLICADO | A:291 |
| R3-17 | APLICADO | B:729 `:1-16,70-83` |
| R3-18 | APLICADO | A:157, A:873 (repositório explícito) |
| R3-20 | APLICADO | A:2466 `Brindes_Sicoob_V2/…:484-485` |

## Resoluções do coordenador

| Item | Resultado | Onde |
|---|---|---|
| DEC-01..05 aprovadas | APLICADO | DEC-03 (04:485 Bling 3 contas); DEC-04 resolve DD-27 (02:16, 04:470, 04:481, 05:39, 05:67, 05:120, 05:148, A:115); DEC-05 resolve DD-11 (A:93, A:1028, A:1037, B:172, 05:88). DEC-01/02 JÁ ESTAVAM |
| DD-120 | APLICADO | 02:17 "(06/12/2026, DD-120, …)" |
| DD-101 / limpeza 730 / 058 | APLICADO | 02:22, 04 tabela de PRs (#3714 + alerta #3709/#3713), A:780 |
| DD-102 | APLICADO | 04:493, 04:501, 05:57, 05:129 |
| Finance #777 (RB-009) | APLICADO | 04 tabela de PRs; A ficha Finance |
| DD-90 (não consertar legado) | APLICADO | 04:740 Graph Sync — "Corrigir" → requisito do herdeiro |
| DD-91 (contagens provam uso) | JÁ ESTAVA | nada nos 5 arquivos (04:118 já diz "cartões de teste"; "mais usado" em 04:349/651 é de execuções do n8n) |
| Totais 47 / 228 / 171 | APLICADO | ver R2-07 e R2-08 |

---

## MUDANÇAS — F3 (revisão final, 06/12/2026)

Escopo: `capitulos/10-DECISOES-E-GLOSSARIO.md`, `00-CAPA-E-VISAO-GERAL.md`, `anexo-COBERTURA-DAS-FONTES.md`, `LEIA-PRIMEIRO-AGENTES-IA.md`, o gerador `validacao/e16/gera_indice.py` e o `capitulos/indice-maquina.json` (regerado). Estado das PRs conferido com `gh pr view` / `gh search prs` às 23:31 UTC de 06/12/2026. Correções do coordenador aplicadas durante o trabalho: (1) a DEC-05 aprovou **só** a cópia da O.S. fechada no Promo Design; o destino da O.S. segue pendente na DD-11; (2) FA-57 e trava K8 (do F4); PRs novas DP #1051, Singu #569, Gifts #4537, Champions #1081, Finance #777; RB-007 em worktree sem PR.

## Achados dos relatórios

| Achado | Resultado | Onde / observação |
|---|---|---|
| R1-01 | APLICADO | DD-101 movida para a 10.1 como decidida (voz para sempre; `lgpd-purge-voice-logs` não pode ser ligada; #3709 e #3713); capa item 2; índice `decidida` |
| R1-02 | APLICADO (LEIA) | LEIA §5 linha da #3709/#3713: "não mesclar com a 058"; §6 nova proibição. 09 e A-CATALOGO: outros editores |
| R1-03 | APLICADO | DD-102 na 10.1 (pede dia 14, recebe dia 15); 10:45 (DD-118), 10.3.1 e 10.3.2 ajustados; índice `decidida` |
| R1-06 | APLICADO | 10.3.2: "peça piloto sempre" e "RN-12 + DD-39" retirados; nota "a primeira peça em toda O.S. é a regra atual" |
| R1-08 | APLICADO | Nova 10.2.11 com DD-121 (papéis da alçada #772), DD-122 (lotes de migration, lista atualizada com #776, #777, #1051, #562, #569, #1079), DD-123 (segredo e `external_seller_map` da #4529); P4 completo na DD-107 (parado desde 05/12 17:36; pedir à TI a conferência) |
| R1-09 | APLICADO (com estado novo) | #4523 **fechada** 06/12 23:23 UTC, tags `…claude-fix-champions-url-261206-1830` (13cf6a6) e `…pr4523-head-final` (f1e53cd) — LEIA §5, capa, DD-123 |
| R1-13 | APLICADO conforme correção do coordenador | DD-11 volta a **pendente** na 10.3 (a DEC-05 só aprovou a cópia da O.S. no Design); recomendação: interna → Fast, externa e fabricado → Supply, o Design guarda e envia; linha "Destino da O.S." retirada da 10.3.1; 10.2.6, 10.2.10 e intro da 10.3 ajustados; capa item 1 e diagrama; índice DEC-05 com título corrigido |
| R1-14 | APLICADO | DD-124 na 10.3 (recomendação do coordenador: o Zapp é a tela que envia; e-mail pela conta Gmail do vendedor integrada ao Zapp; Fuxico rastreia); liga à DD-74/Z-D7 |
| R1-15 | APLICADO | DD-125 na 10.3 (100 por semana, por closer; liga à FA-49); DD-41 deixa de dizer "corrigir" e aponta a DD-125 |
| R1-17 | APLICADO (parte da Parte 10) | DD-85: calendário do sistema do Marketing (DD-88), Task Gifts só pontos. Demais arquivos: outros editores |
| R1-19 | APLICADO (LEIA) | LEIA §3.1: aviso de que os dossiês são de 16:18, anteriores às decisões; vale a Parte 10. LEIAME e dossiês: fora do escopo |
| R1-24 | APLICADO conforme correção | Diagrama da capa: "destino pendente DD-11 (recomendação: externa e fabricado → Supply, RB-068); cópia no Design (DEC-05)" |
| R1-26 | APLICADO | Repositório privado `adm01-debug/promo-ecossistema-docs` na capa e no LEIA §3 (fonte em `_fonte/capitulos/`, scripts em `_fonte/scripts/`). LEIAME: fora do escopo |
| R1-27 | APLICADO | 10.3.2: chave e validação no Singu (DD-120; até o RB-015 no Finance); videochamada pelo Compras (recomendação da DEC-19, pendente) |
| R1-28 | APLICADO | Índice regerado: DD-101/102/48 `decidida` (10.1); DD-14 `decidida` (10.3.1); DD-35/36 `decidida` (✅ na 1ª coluna); DD-79 `decidida_em_parte`; DD-11 `conflito_pendente` |
| R1-29 | APLICADO | DD-48 movida para a 10.1; frase repetida removida; DD-29 diz "decidido pelo dono na DD-48" |
| R1-32 | APLICADO | DEC-10: nota de que o exemplo do dono põe a expedição no Loggi; recomendação precisa do OK |
| R1-04, R1-05, R1-07, R1-10, R1-11, R1-12, R1-16, R1-18, R1-20–R1-23, R1-25, R1-30, R1-31, R1-33 | NÃO APLICADO | Fora dos meus arquivos (outros editores / memória). Na Parte 10 não havia "Diretora Financeira" nem "Assistente Administrativo"; a DD-121 registra coordenadora financeira (Danila) e analista financeiro (Clarkson), com nota do cargo no Bitrix |
| R2-04 | APLICADO (LEIA) | #3713 no LEIA §5 e na DD-45/DD-101 |
| R2-05, R2-11 | APLICADO | = R1-01 e R1-03 |
| R2-06 | APLICADO (capa) conforme correção | Capa:206; anexo do plano: outro editor |
| R2-07 | APLICADO (LEIA) | 47 eventos em §1 e §3.1; descrição do índice |
| R2-08 | APLICADO (LEIA/índice) | 228 cartões; descrição do anexo no índice |
| R2-10 | APLICADO | promo-tarefas #1–#4 mescladas (capa, LEIA §5, DD-88, glossário); RB-003/004 fora de "Próximos cartões" |
| R2-12 | APLICADO | Âncora da Parte 8-B no sumário da capa |
| R2-13 | NÃO APLICADO | É do `montar-v1.3.sh` (coordenador) |
| R2-16 | APLICADO | Cobertura linhas 28–29 marcadas como superadas; §8 item 3 com "Superado na v1.3" |
| R2-18 | APLICADO | = R1-28 |
| R2-20 | APLICADO | Cobertura: "59 aberturas de BizProc… (54 distintos, todos apagados)" |
| R2-23 | APLICADO | Capa 1.1: 452/3.263 (27/11) × 456 API / 458 telas / 3.227 etapas (06/12) |
| R2-24 | APLICADO | E1–E17 na capa, no LEIA e no glossário (+ `MUDANCAS-Fn`) |
| R2-25 | APLICADO (texto) | Capa: `c5-partes` e `heranca-H-*` marcados como não publicados. Publicar ou não é do `publicar-fontes.sh` (coordenador) |
| R2-26 | APLICADO | LEIA §5 com CI conferido às 23:31 UTC por PR |
| R2-27 | APLICADO (LEIA) | "6 ondas absorvidas pelas ondas 0–8 do plano" |
| R2-29 | NÃO APLICADO | Suspeita; o dono respondeu "todos aprovados!" à lista com as recomendações; DD-26/DD-30 já dizem que falta o contador |
| R2-01, R2-02, R2-03, R2-09, R2-14, R2-15, R2-17, R2-19, R2-21, R2-22, R2-28, R2-30 | NÃO APLICADO | Fora dos meus arquivos |
| R3-01..R3-20 | NÃO APLICADO | Nenhum cai nos meus arquivos |
| R4-01 | APLICADO | LEIA §5 refeito (23:31 UTC), com #2/#3/#4, #776/#777, #562/#569, #1051, #4537, #1081; próximos cartões sem RB-003/004 |
| R4-02 | APLICADO (estado novo) | #4523 já fechada e com tag no `f1e53cd` |
| R4-03 | APLICADO | = R1-01/R1-03 + índice |
| R4-04 | APLICADO | LEIA §3: repositório oficial, `_fonte/`, `_tmp` é rascunho; gerador aceita rodar de `_fonte/scripts/` |
| R4-05 | APLICADO | LEIA §5 "não mesclar com a 058" |
| R4-06 | APLICADO | CI por PR, inclusive checks vermelhos nas mescladas (herdado? NÃO VERIFICADO) |
| R4-07 | APLICADO | 47 eventos |
| R4-08 | APLICADO | Travas T1–T9, D1–D14, F1–F10, C1–C6, **K1–K8**, O1–O7 (K8 já está no anexo, F4) no LEIA, DD-88 e glossário; índice com `travas` e `faixas_de_travas` |
| R4-09 | APLICADO | LEIA §4: "Regra nº 1–31" × "R-nn (BX-B1/BX-B2)" |
| R4-10 | APLICADO no texto | LEIA:101 e cobertura (41, 102, 252, 297, 349, 360, 367) sem caminho `validacao/` que vire `fontes/` inexistente. O `sed` de volta no `montar-v1.3.sh` e a lista do `publicar-fontes.sh` são do coordenador |
| R4-13 | JÁ ESTAVA | A frase "caminhos com UUID" do `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md:2139` já tinha sido corrigida por outro editor; acrescentei no LEIA §6 a proibição de chamar/divulgar webhook (caminhos legíveis, sem autenticação) |
| R4-15 | APLICADO | LEIA §1.15 (quando chamar o dono) e §2 com GRANT+RLS na mesma migration, plano de bot não é ordem do dono, Git (branch `claude/<tipo>-<slug>-<AAMMDD-HHMM>`, CI verde para mesclar, tag `arquivo/<data>/<nome>`) |
| R4-16 | APLICADO | Índice: 0 caminho inexistente (os 16 saíram); todo arquivo publicado listado (297; 0 publicado fora do índice); os 3 `MUDANCAS-F1/F2/F4` entram na próxima publicação |
| R4-17 | APLICADO | Índice: uma entrada por dossiê (`dossie`), projeto do Promo Brindes V1 e Premium V1 pelo AGENTS.md; cartões com `estado` e `prs` (do LEIA §5 e do anexo do plano §0.1) |
| R4-19 | APLICADO | E17 descrito no LEIA |
| R4-20 | APLICADO | `data_motivo` quando a fonte não tem data; `gerado_por` aponta `_fonte/scripts/gera_indice.py` |
| R4-21 | APLICADO | LEIA §3.2 linha de acessos |
| R4-22 | APLICADO | `BARRADOS.txt` no LEIA e na capa |
| R4-23 | APLICADO em parte | LEIA §1.2 com 124 SPAs/128 entidades e 456/458/457 funis. LEIAME: fora do escopo |
| R4-25 | APLICADO como recomendação | Capa e LEIA §3: cópia do servidor só para Diretoria e TI (quem acessa hoje: NÃO VERIFICADO) |
| R4-26 | APLICADO | LEIA §2: e-mail funcional da empresa pode aparecer |
| R4-11, R4-12, R4-14, R4-18, R4-24 | NÃO APLICADO | Fora dos meus arquivos (scripts de publicação, anexos de outros editores, processo de commit) |

## Pedidos do prompt fora dos relatórios

- Resoluções do brief na Parte 10: DD-48, DD-101, DD-102 decididas (10.1); DEC-01..05 aprovadas (com a DEC-05 corrigida); DD-120 decidida; pendências novas DD-121..DD-125; FA-01..FA-57.
- Gerador `validacao/e16/gera_indice.py`: caminhos por variável/local do script; sistemas por dossiê; status das decisões (10.3.1 = decidida; "pendente" no ✅ = decidida_em_parte; `tipo: acao_do_dono` na 10.2.11; DEC-05 com título corrigido); cartões sem duplicata (só tabelas com cabeçalho "ID"); `estado`/`prs`; `travas` + `faixas_de_travas`; arquivos pela regra do `publicar-fontes.sh` + sistemas/versões/LEIAME publicados. Resultado: sistemas 35, decisões 144 (125 DD + 19 DEC; 87 pendentes, 52 decididas/em parte, 5 conflitos: DD-11, DD-28, DD-31, DD-124, DD-125), cartões 228, falhas 57, eventos 47, travas 54, arquivos ≈298.

---

## MUDANCAS-F4 — correções da revisão final (06/12/2026, ~23:45 UTC)

Arquivos editados (só estes): `capitulos/anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-TAREFAS-KANBAN-CALENDARIO.md`, `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`, `anexo-GESTAO-DE-ACESSOS.md`, `anexo-PLANO-REPLICACAO-BITRIX.md`, `anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md`, `anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`, `08-BITRIX24-DE-PARA.md`, `08b-N8N-AUTOMACOES.md`, `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md`.
Estado de PR conferido com `gh pr view` às 23:32 UTC. Tabelas conferidas por script (colunas iguais ao cabeçalho, pipes escapados): 0 tabela quebrada. Marcas fora das 5 oficiais nos 10 arquivos: 0.

## Achados

| Achado | Resultado | Onde / observação |
|---|---|---|
| R1-04 | APLICADO (parte minha) | PLANO RB-178: pagamento no dia 15 (DD-102) no texto e no critério "pedido no dia 14 e pagamento no dia 15; pedido de 35% recusado". 04/05 são de outro editor |
| R1-05 | APLICADO (parte minha) | TAREFAS regra 24: DD-48 decidida (2º 50% depois da triagem aprovada); "ainda está pendente" removido |
| R1-07 | APLICADO | AUTOMACAO Próximos passos 2: "Não corrigir o n8n `PIX - Validacao` (DD-90)…"; PLANO item 10 e §6 registram a correção |
| R1-10 | APLICADO (parte minha) | FALHAS 21/163/206/256 com "RESOLVIDO 06/12 22:09 UTC"; ZAPP Z-D1 decidida e aplicada, itens 209/245 feitos |
| R1-11 | APLICADO | BITRIX :10, :24 (DD-91, cartões de teste), :1284 e :1454 sem "a mais usada" |
| R1-12 | APLICADO, com a correção do coordenador | PLANO item 7 e §4: DEC-01..05 ✅ aprovadas; DEC-05 = só "O.S. fechada guardada no Promo Design"; **DD-11 (destino) separada e pendente**, travando RB-068 (flag do RB-068 e do RB-076 trocada de DEC-05 para DD-11) |
| R1-15 | APLICADO | FALHAS FA-49 e ação 18: "levar ao dono o teto do rodízio (DD-125)" em vez de "corrigir DD-41" |
| R1-17 | APLICADO (parte minha) | 08b:428 (herdeiro = `promo-tarefas`/Zapp; Task Gifts só pontos); ACESSOS matriz "Task Gifts · pontos" |
| R1-22 | APLICADO (parte minha) | 08b R-N3-05: "superada pela DD-41" |
| R1-23 | APLICADO | BITRIX :1518 [CONSTRUÍDO] teto 30% (DP #1042); :1985/:2047 "corrigido pela DP #1042, DD-118" |
| R1-25 | APLICADO | ACESSOS §5 (modelo de migration) e TAREFAS (`responsavel_id`): `tarefas_meu_colaborador_id()` devolve nulo para conta inativa/vencida (`promo-tarefas` README:51, sql:46, conferido em origin/main) |
| R1-31 | APLICADO | AUTOMACAO §5: item 1 condição cumprida pela DEC-04; item 5 pendente na DEC-19 |
| R2-01 | APLICADO (parte minha) | igual R1-05 |
| R2-02 | APLICADO | FALHAS 21, 64, 163 (gravidade "resolvida em 06/12"), 206, 256; alerta #3709/#3713 (migration 058) |
| R2-03 | APLICADO | ZAPP §5: resolvido + atenção #3709/#3713; Z-D1 ✅; item 1 dos Próximos passos retirado (entrou o alerta da 058 como 3º) |
| R2-06 | APLICADO (parte minha) | PLANO §0 item 7 e §4 (ver R1-12). Capa é de outro editor |
| R2-07 | APLICADO (parte minha) | AUTOMACAO :4 "47 eventos (1/1/15/2/28)" e riscos "28 de 47 a construir" |
| R2-09 | APLICADO (coerência, fora da lista do achado) | AUTOMACAO :491 e TAREFAS :334: Finance #750/#776; #770 fechada sem merge |
| R2-14 | APLICADO (parte minha) | ACESSOS :6, :233, :251 (**Risco:** por extenso); BITRIX :1552 "[CONSTRUÍDO, SEM TESTE] 1"; também PLANO "[CONSTRUÍDO com lacuna]" → [PARCIAL] |
| R2-15 | APLICADO (parte minha) | ACESSOS :173, :174, :176, :194, :408, :458 → "coordenadora financeira" (nota do cargo do Bitrix "Diretora - Financeiro"; DD-121) |
| R2-17 | APLICADO | PLANO §0 item 6 e nova §0.1 (tabela de execução); a #4523 já está **FECHADA** (23:23 UTC) com as 2 tags |
| R2-19 | APLICADO | FALHAS FA-36: `\|\| true` escapado (2×) |
| R2-21 | APLICADO | 08:126 "em 14 modelos (a V-25 dizia 13…)" |
| R2-27 | APLICADO | AUTOMACAO :4 e §5: 6 ondas absorvidas pelas ondas 0–8 do plano |
| R3-03 | APLICADO (parte minha) | AUTOMACAO §2.4 C5 → [PARCIAL] (motivo só na tela `OrderDetailModal.tsx:433`; função aceita sem motivo `lalamove-api/index.ts:1017`; taxa [A CONSTRUIR]); conferido no clone |
| R3-04 | APLICADO | AUTOMACAO :78 (testes `cancel-204.test.ts` e `priority-fee.test.ts` existem em origin/main) |
| R3-05 | APLICADO (parte minha) | TAREFAS :330 rota `/clientes/analise-credito` (`financeiroRoutes.tsx:175`, conferido) |
| R3-14 | APLICADO | AUTOMACAO :170 e :539 → `…tasks_notify_due_cron.sql:54` |
| R3-15 | APLICADO | AUTOMACAO :333 → `useAnalisesCredito.ts:146-175` |
| R3-16 | APLICADO | PLANO RB-142 → `executar-regua-cobranca/index.ts:253-260` + `whatsapp-ia-proativo/index.ts:678` (conferido) |
| R3-19 | APLICADO | TAREFAS :55 e PLANO RB-001 → `workItem.types.ts:1-77` |
| R4-10 | APLICADO só na fonte (parte minha) | BITRIX :1684 "dado cru não publicado, na pasta de trabalho…". Script `montar-v1.3.sh`: NÃO APLICADO (fora do meu escopo) |
| R4-13 | APLICADO no texto | BITRIX :2139 (caminhos legíveis, sem autenticação, risco aceito P12). Troca do host nos `fontes/bx2/ROBOS` publicados: NÃO APLICADO (é no `publicar-fontes.sh`, fora do escopo) |
| R4-14 | APLICADO | AUTOMACAO nova trava **K8** (+ estado [PARCIAL] na §2.4: kit de eventos POST assinado em `promo-tarefas/edge/_shared/promo-tarefas/eventos.ts:78-104`); FALHAS novo **FA-57**; PLANO §7 linha nova, RB-004 e §6 (C1–C6, K1–K8, O1–O7) |

## Pedidos do prompt (além dos achados)

- PLANO: DEC-01..05 aprovadas (DEC-05 corrigida pela mensagem do coordenador); RB-001/003/004 **feitos** com links (promo-tarefas #1/#2/#3; #4 vendor-sync); RB-005 DP #1045; RB-006 DP #1051; RB-007 em execução (worktree `rb007`, sem PR às 23:32); RB-008 Supply #865; RB-009 Finance #777; RB-010/016 Finance #772; RB-015 Singu #569; RB-034 Gifts #4537; RB-042 Champions #1081 — na §0.1 e no início de cada cartão. Singu #557 marcada como mesclada (22:25 UTC). Total "≈ 121,25".
- REGRAS-PAGAMENTO §D: `pix_accounts` existe no Singu (a leitura "nenhuma tabela" estava errada) → [PARCIAL]; DD-120; PRs #772/#865/#777/#569 em andamento; DD-121.
- 08b: vale — dia 14 pede, dia 15 paga (DD-102); teto 30% (DD-118); recomendação de "corrigir" fluxo 172 trocada por "sem conserto (DD-90)".
- ZAPP Z-D7: e-mail sai pela conta Gmail corporativa do vendedor integrada ao Zapp (DD-124, confirmar com o dono).

## Para o coordenador propagar (fora dos meus arquivos)

1. **FA-57** é novo: a Parte 9.8, o `indice-maquina.json` (FA 1..57) e o LEIA-PRIMEIRO precisam incluí-lo; FALHAS §2 já diz "total 57".
2. LEIA-PRIMEIRO:125 (R4-08) deve dizer **K1–K8** (não K1–K7), C1–C6, O1–O7.
3. RB-007 ainda sem PR: quando abrir, atualizar a §0.1 do plano.
