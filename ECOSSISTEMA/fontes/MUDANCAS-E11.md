# MUDANCAS-E11 — Bitrix24: anexo de automações e kanbans + correções da Parte 8 (06/12/2026)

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
