# VALIDAÇÃO PELA TELA — afirmações da auditoria Bitrix24 × o que as telas mostram (06/12/2026)

Conferido contra: `BX-B1.md`, `BX-B2.md`, `BX-B3.md` e `capitulos/anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`.
Fonte nova: leitura **só de leitura** das telas pelo navegador logado do dono — 457 telas "Regras de automação" (JSON que o painel carrega), 230 modelos de etapa no Criador de Fluxo de Trabalho, 42 listas "Processos de negócio" (coluna "Executar automaticamente"), 59 aberturas de BizProc chamados por robô, Permissões de acesso, Outras configurações, telefonia e processos/listas. Detalhe: `bx2/ROBOS/ROBOS-<entityTypeId>.md`, `bx2/ROBOS/ROBOS-RESUMO.md`, `bx2/ACESSOS-TELAS.md`; cru em `~/projetos/_tmp/claude/bx-ui/`.

Legenda: **CONFIRMADA** = a tela mostra o mesmo · **CORRIGIDA** = a tela mostra outra coisa (o que vale está na coluna) · **NÃO CONFERÍVEL** = a tela não mostra isso (motivo).

## 1. Resumo em 10 linhas

1. **"Os robôs de etapa não saem pela API; lista da tela de 27/11 não reconfirmada" → agora reconfirmada inteira:** 246 etapas com automação (230 modelos editados no Criador + 16 etapas com robôs simples) em 107 funis; 350 funis sem nada; **0 gatilhos** em 457 funis.
2. Todos os IDs de robô da lista de 27/11 existem e estão onde o dossiê dizia (Orçamento, Artes, Negócio, Item, O.S., 2212, 2216, 2226, 1136, 1452, 1218, 1222, 1230, 1234, 2006, 1502, 1238) — **exceto o 1280**, que é de Contas a Pagar (1136), não da Ordem de Compra (2216).
3. **Correção grande:** os **54 BizProc que os robôs de etapa mandam iniciar estão apagados** (181 chamadas em 61 modelos de etapa; o Criador abre vazio). Não é só o 3188/3190 do crédito: toda cadeia "robô cria cartão → BizProc preenche o cartão" está quebrada no 2º passo.
4. **Correção grande:** **nenhum robô de etapa chama um BizProc "(Claude)"**, e dos 73 BizProc manuais só 6 são chamados por outro BizProc. Logo 4548 (+2% da compra), 4544 (grupo de produção do item), 4550, 4596/4598 (crédito), 4530 (mockup volta ao orçamento), 4758 (ranking), 4764/4766 (PIX) e 4852 só rodam se uma pessoa ou o n8n os iniciar (n8n: NÃO VERIFICADO).
5. **4852 manual e desligado: CONFIRMADA** (lista do Orçamento: "Executar automaticamente = Não"; nenhum robô o chama).
6. **1502 tem robô 1534: CONFIRMADA e ampliada** — a Expedição Entradas tem 3 etapas automáticas (1530 move para conferência, 1534 tarefa "Confirmar o Recebimento", 1538 cria cartão no Recebimento 2178).
7. **Webhooks:** além das 21 chamadas dentro dos 170 BizProc, há **118 chamadas ao n8n dentro dos robôs de etapa**, 17 delas para **URL de teste** (`webhook-test`) — inclusive a emissão de NF pelo Bling (1474, `nfe-bling`).
8. **Correções menores:** Lalamove tem 16 etapas com robô (não 11); o 736 também cria o Negócio Distribuído 2274; o 1030 (Entregas) só muda de funil; os 1148/1238 (NF) não criam boleto; RH 1550 e Inteligência 1316/1320/1324 usam um **aplicativo removido** (robô órfão, não roda); nenhum robô de Artes cria a tarefa "Revisão de Layout" (o único robô que cria tarefa é o 1478 Triagem).
9. **Gatilho de disparo dos 157 BizProc do CRM:** a coluna "Executar automaticamente" das telas bate 157/157 com o que a API deu ao B2 (ao criar/ao alterar/manual).
10. **Lead por ligação: CONFIRMADA na configuração** — as 5 linhas de telefone criam lead automaticamente para **todas as chamadas** (entrada e saída), com a origem "Marketing | Whatsapp".

## 2. Afirmações, uma por linha

### 2.1 Robôs de etapa (lista do dossiê de 27/11, BX-B2 §2.3, anexo §4)

| # | Afirmação (onde) | Resultado | O que a tela mostra (06/12) |
|---|---|---|---|
| V-01 | Lead: 7 robôs de aviso — na hora, em 1 dia, chefe em 3 dias (B2 §2.3; anexo l.104) | CONFIRMADA | 7 robôs simples em 3 etapas: "Não designado" (aviso imediato, aviso +1 dia após o anterior, "Controle" ao chefe +3 dias), "Clientes \| Catalogar" e "Processada" (aviso imediato + chefe em 3 dias). Textos padrão em inglês do Bitrix. `ROBOS-1.md` |
| V-02 | "27 processos do modelo 1 = conjunto de robôs do Lead" (anexo §5.4) | CONFIRMADA | O modelo de etapa da etapa "Não designado" do Lead tem ID **1** (`indice.json`). |
| V-03 | Orçamento: 486, 522, 498, 1716, 1506, 1714 e 490; o 490 cria o negócio no funil 30 (B2 §2.3; anexo l.223) | CONFIRMADA | Os 7 existem. 486 dá o título "ORÇAMENTO – empresa – ID"; 522 cria o cartão de Artes 1114 e avisa a Heloisa Santos (Coord. Arte-Criação) pelo chat; 498/1506 avisam o vendedor; 1716 atualiza o cartão de Artes; 1714 envia proposta por WhatsApp (Whatcrm, linha 44) ou e-mail e move para "Negociação"; **490 cria o Negócio no funil 30, etapa "Validar Dados"** — mas os BizProc 2496/2510/2720 que ele chama por produto estão apagados. `ROBOS-7.md` |
| V-04 | Artes 1114: 754/764, 1734, 1786, 756 — fila, devolve a "Aguardando" sem designer ou briefing (B2; anexo l.224) | CONFIRMADA (com nuance) | 754/764 criam o cartão do designer só se o "Design Responsável" for do departamento Arte-Criação, por prioridade (ALTA/OUTRAS), e chamam o BizProc 2026 (apagado); 756 volta para "Preparação"; 1734 manda para aprovação do coordenador; 1786 chama o 2406 (apagado) e devolve o layout ao vendedor. `ROBOS-1114.md` |
| V-05 | "Os robôs de Artes criam as tarefas 'Revisão de Layout'" (anexo l.224 e §5.5) | CORRIGIDA | Nenhum dos 5 modelos de Artes cria tarefa. Em todo o CRM só **1** robô cria tarefa: 1478 Triagem ("Executar Triagem – {título}"). As 19 tarefas abertas de 11/2025 vieram de um robô que não existe mais. |
| V-06 | Negócio: 1688 (→ Análise 2006) e 736 (ganho → NF 1474 + Itens 2054 + Planejamento 1452) (B2; anexo l.105) | CORRIGIDA (ampliada) | 1688 cria o cartão na 2006 e chama o 3186 (apagado). **736 cria NF 1474, Negócio Distribuído 2274, Itens 2054 e Planejamento 1452**; chama 4388, 4352, 1814, 2936 e 2266 — todos apagados. Os outros funis de Negócio (0 e 42) não têm robô. |
| V-07 | 2006: 2204/2206 chamam 3188/3190, que não existem mais (B2; anexo l.723, §10.2) | CONFIRMADA | Os dois só fazem "iniciar 3188/3190"; o Criador abre os dois vazios. |
| V-08 | Item 2054: 1810 cria O.S. 1118 + Solicitação 2212 + cotação de gravação (anexo l.106) | CONFIRMADA (com nuance) | 1810 cria a O.S. 1118 e **até 4 cartões na 2212** (um por grupo de produto; a "cotação de gravação" é um deles); chama 2244, 2242, 2938, 2940, 3158, 3260 — todos apagados. |
| V-09 | O.S. 1118: 3078, 1458 "avisos e etapa" (anexo l.225) | CONFIRMADA | 3078 avisa o coordenador de fechamento no chat; 1458 copia o layout (JPG) para a Ordem de Compra 2216. |
| V-10 | 2212: 2458, 3010, 3012, 2462 (URL de teste), 2468 (→ 2216) (anexo l.296) | CONFIRMADA | 2462 chama o n8n de produção **e** o de teste (`webhook-test/Enviar-Mensagem-COT-Fornecedor-Compras`); 2468 cria a Ordem de Compra 2216 e chama o 3008 (apagado). |
| V-11 | 2216: 3060, 3062, 3064, 3066 (→ 1136), **1280**, 3096, 3074 (→ 2226), 3076 (anexo l.297) | CORRIGIDA | Todos existem na 2216 **menos o 1280**, que é da Contas a Pagar 1136 (etapa "Pagamento Realizado", atualiza a 2216). 3062 = pedido automático XBZ/SPOT pelo n8n; 3076 cancela (SPOT na URL de teste). |
| V-12 | 2226: 2440, 2448, 2454 (libera Lalamove 1690 / Acomp. 1230 / Cotação 1218) (anexo l.298) | CONFIRMADA | 2440 avisa o responsável ("rastreio iniciado") e define o transporte: fornecedor XBZ → "Interno São Paulo/SP (Lalamove)"; SPOT com local de coleta → Lalamove (regra escondida, não estava na auditoria); 2454 cria 1690, 1230 e 1218 (BizProc 2126, 3144, 4346 apagados). |
| V-13 | 1136: 1270/1272 aprovação acima de R$ 3.000; 2028 PIX → BizProc 4764; 1274; 1276 (teste); 1280; 1746 (anexo l.724) | CONFIRMADA / CORRIGIDA | 1270/1272: valor > 3.000 → aprovação de **Abner Pereira (Coord. Tecnologia e Processos)**, botões "Pagamento Autorizado/Recusado" — CONFIRMADA. **2028 não chama o 4764**: só chama o n8n `pix-validar` se o pagamento estiver aprovado, senão volta à etapa anterior — CORRIGIDA. 1276 = URL de teste — CONFIRMADA. Há também robô simples no funil 912 (boletos) que chama o n8n. |
| V-14 | 1452: 2268, 4376/2270, 2272 (teste), 2274, 2284 (anexo l.635) | CONFIRMADA | 2270 sem ação; 2272 só URL de teste. |
| V-15 | 1218: 1094, 1788, 1098, 1100, 1102, 1110 (o 1110 cria 1230 + NF 1470/1474 + Lalamove 1690 ou Coleta 1222) (anexo l.636) | CONFIRMADA | Igual; BizProc 3144, 4384, 4388, 3118 chamados pelo 1110 estão apagados. Ação "Mensagem de Whatsapp" do 1102 desligada. |
| V-16 | 1222: 1018 (→ 1230 + 1502) (anexo l.637) | CONFIRMADA (ampliada) | Mais 1040 (NF pela URL de teste) e 3120 (chama 3106, apagado). |
| V-17 | 1230: 1488/1490/1492 rastreio Rodonaves a cada 2 h; 4436 (teste); 1500 (→ 1234) (anexo l.638) | CONFIRMADA | Laço "enquanto" com webhook `Acompanhar-Entrega-Rodonaves` e espera de 2 h, só quando a transportadora é Rodonaves. |
| V-18 | 1234: 1034/1036/1030 copiam a SPA (anexo l.639) | CORRIGIDA (parcial) | 1034/1036 copiam o cartão entre os funis de motorista; **1030 só muda o cartão para o funil 214** (não copia). |
| V-19 | Lalamove 1690: 11 robôs (anexo l.640) | CORRIGIDA | **16 etapas com robô**: 11 no funil 730 (Automático) + 5 no 876 (Agendamentos). O 1306 (Cotação) é o modelo do processo travado desde 11/03. |
| V-20 | 1502 tem robô 1534 "Confirmar o Recebimento" (B2 achado 4; anexo l.641) | CONFIRMADA (ampliada) | 1534 abre a revisão "Confirmar o Recebimento" para o responsável em variável e move para sucesso. Há também **1530** (move para conferência) e **1538** (cria cartão no Recebimento 2178). |
| V-21 | NF 1474/1470: 1148/1238 (NF → Boleto 1238); Boleto: 1196 (anexo l.725) | CORRIGIDA | 1148/1238 gravam "frete PRÓPRIO" quando não há transportadora (o 1148 ainda escolhe o emitente pela empresa); **não criam boleto**. A emissão é 1202/1242 (n8n; o 1202 usa `webhook-test/nfe-bling`) e 1206/1246 atualizam 1506 e 1230. 1196 (boleto) chama o n8n — CONFIRMADA. |
| V-22 | Recebimento 2178: cópia de SPA (funil 1570 fracasso → 1566) (anexo l.380) | CONFIRMADA (ampliada) | Robô 2400 no 1570 "Peças sem conserto" copia para o 1566. Há mais 4 modelos (3056, 2376, 3278, 4312) que criam cartões em 2178/2186/1752 chamando BizProc apagados (3178, 4322, 4310). |
| V-23 | DP 1556: robôs copiam a SPA 536 → 568 → 570 → 572 (anexo l.797) | CONFIRMADA | 1140 (funil 536) → 568; 1142 (568) → 570; 1144 (570) → 572. |
| V-24 | RH 1550: robô → n8n "RH-Escavador"; Inteligência 1316/1320/1324: robôs → n8n (anexo l.159, l.797) | CORRIGIDA | Os 6 robôs (1550, 1806, 1316, 1320×2, 1324) são de um **aplicativo que não está mais instalado** (`rest_ec315e…` some da lista de robôs disponíveis). Não rodam. |
| V-25 | Robôs 2462, 1276, 2272, 4436 apontam para URL de teste (anexo §10.2) | CONFIRMADA (ampliada) | São **17 chamadas** de URL de teste em 13 modelos: também 1040, 1202 (NF Bling), 3076 (cancelar SPOT), Silk 1296/1304/1970/2050 (`Buscar-DataeHora-Agendamento-Silk`), 1266, 1674. `ROBOS-RESUMO.md` |
| V-26 | 1746 + 3096 mandavam o comprovante ao fornecedor duas vezes (anexo l.724) | CONFIRMADA | 1746 (1136) chama `Enviar-Comprovante-fornecedor` e 3096 (2216) chama `Enviar-Comprovante-Pagamento`, cada um 2 vezes no próprio modelo. |
| V-27 | "Os robôs de etapa só aparecem na tela de 27/11; só 1272, 1534, Lead e 1306 confirmados ao vivo" (anexo §12; B2 §7) | CORRIGIDA | Agora todos lidos ao vivo em 06/12 (ver `ROBOS-*.md`). |

### 2.2 Gatilhos, BizProc e disparo

| # | Afirmação (onde) | Resultado | O que a tela mostra |
|---|---|---|---|
| V-28 | "0 gatilhos" (B3 achado 5; anexo §5.4, §12) | CONFIRMADA | `TRIGGERS = []` nas 457 telas de automação lidas hoje. |
| V-29 | "459 telas de automação vazias" (anexo §5.4) | CORRIGIDA | São 458 funis na lista (Lead, 3 de Negócio, Orçamento, Fatura, 452 de SPA); 457 abriram; **107 têm robô** (o bloco de gatilhos é que está vazio em todos). |
| V-30 | 4852 "Prazo e Cobrança" é manual e nada o dispara (B2 achado 5; anexo §1.6, §10.2; R-06) | CONFIRMADA | Lista de Processos do Orçamento: "Executar automaticamente = Não"; nenhum robô de etapa nem outro BizProc o inicia. |
| V-31 | 81 BizProc manuais "chamados por robô ou n8n" (B2 §1.2) | CORRIGIDA | Nenhum robô de etapa chama BizProc "(Claude)". Dos 73 manuais do CRM, só 6 são chamados por outro BizProc (4838, 4840, 4616, 4508, 4482, 4538). Os outros 67 dependem de pessoa ou do n8n (NÃO VERIFICADO se o n8n os inicia). |
| V-32 | Disparo (ao criar / ao alterar / manual) dos 170 modelos (B2 §2.2) | CONFIRMADA | 157 modelos do CRM conferidos na coluna "Executar automaticamente" das 42 listas: 157/157 iguais à API. (Os 13 de listas/Drive não estão nessas telas.) |
| V-33 | "Todos os robôs-chave encadeiam o pedido" — cadeias A–F (B2 §2.4; anexo §6) | CORRIGIDA | Os passos "robô cria o cartão na próxima SPA" existem e estão ligados. Os passos "robô inicia BizProc" **todos apontam para modelos apagados** (54). Passos que dependem de BizProc "(Claude)" manual (4548, 4544, 4550, 4596/4598, 4530, 4758, 4764/4766, 4852) **não são disparados por nenhum robô**. Só rodam sozinhos os "(Claude)" com "ao criar/ao alterar" (ex.: 4518 +2% na O.S., 4776 mockup por item, 4810 SLA de layout, 4536 dados da empresa). |
| V-34 | "Webhooks de saída: 21 chamadas em 20 BizProc" (B3 achado 6; anexo §5.5) | CORRIGIDA (ampliada) | Vale para os 170 BizProc. Os robôs de etapa têm **mais 118** chamadas: 80 `n8n.atomicabr.com.br/webhook`, 21 `webhook.atomicabr.com.br/webhook`, 17 `…/webhook-test`. |
| V-35 | "Atividades nos 170 modelos… nenhum modelo cria tarefa" (anexo §5.5) | CONFIRMADA (com acréscimo) | Nos robôs de etapa: 1 tarefa (1478), 2 aprovações (1270/1272) e 1 revisão (1534). |
| V-36 | R-17 pagamento acima de R$ 3.000 passa por aprovação (B2 §4) | CONFIRMADA | 1270/1272: condição "Valor > 3000", aprovador Abner Pereira. |
| V-37 | R-13 validação da chave PIX (TI valida) (B2 §4) | CONFIRMADA (com nuance) | O robô 2028 manda ao n8n `pix-validar` só depois da aprovação; o BizProc 4764/4766 é manual e nenhum robô o chama. |
| V-38 | R-04 mockup por item (4776) | CONFIRMADA | Lista do Orçamento: 4776 "ao criar e ao alterar". |
| V-39 | R-05 fila de criação parada (4810) | CONFIRMADA (disparo) | 4810 roda "ao criar" (lista da SPA 1114). Prazo/texto: NÃO CONFERÍVEL na tela de robôs (está dentro do BizProc). |
| V-40 | R-01 tiragem +2% (4518/4548/4604/4630) | CORRIGIDA (disparo) | 4518 e 4630 rodam "ao alterar"; **4548 e 4604 são manuais e nenhum robô os chama**. A conta (arredondamento) está no BizProc: NÃO CONFERÍVEL pela tela. |
| V-41 | R-02, R-03, R-07…R-12, R-14…R-16 (conteúdo dos BizProc) | NÃO CONFERÍVEL (conteúdo) / CONFIRMADA (disparo) | O conteúdo está dentro dos BizProc da API (já decodificados no B2); a tela de robôs não os mostra. O disparo bate com a API (V-32). Nota: 4578, que o B2 associa a R-07 (divergência de volumes), aparece na tela com o nome "Nome Card (Claude)" — conferir o conteúdo no `dec/4578.md`. |
| V-42 | R-12 "4542 tem a URL do n8n quebrada" e demais defeitos de BizProc | NÃO CONFERÍVEL | Conteúdo de BizProc da API, não de tela de robôs. |

### 2.3 Entrada de lead, configurações e acessos

| # | Afirmação (onde) | Resultado | O que a tela mostra |
|---|---|---|---|
| V-43 | Leads novos vêm da ligação (origem CALL renomeada "Marketing \| Whatsapp"), criados por quem ligou (B3 achado 3; anexo §3) | CONFIRMADA | Telefonia, as 5 linhas: "automaticamente cria um novo Lead" para **"Todas as chamadas"**, origem "Marketing \| Whatsapp". Inclui chamadas de saída. |
| V-44 | B1: "97 % dos leads vêm do WhatsApp do próprio vendedor" | CORRIGIDA (já corrigida no anexo) | É a telefonia (V-43). |
| V-45 | Canal Aberto Whatcrm (linha 44) cria lead, fila só com o Diretor (B3) | NÃO CONFERÍVEL nesta passada | A página do canal não foi aberta; os dados vêm da API (`CRM_CREATE=lead`, fila "all"). |
| V-46 | "A credencial não lê gatilhos/robôs/placements" (B3 achado 5) | CONFIRMADA (e superada) | Pela tela, lidos robôs e gatilhos de todos os funis. |
| V-47 | Fatura (31) e Negócio funis 0 e 42 sem automação | CONFIRMADA | Sem robô e sem gatilho. |
| V-48 | "1 funil de Negócio apagado (40)"; só 3 funis de Negócio (B1) | CONFIRMADA | A tela de automação do Negócio mostra os funis 0, 30 e 42. |
| V-49 | Empresa: modelos 4482–4490 manuais; Contato 4738 "ao criar" (B2) | CONFIRMADA | Empresa: 6 modelos, todos "Não" (manual), inclusive "Atualiza CNPJ (Claude)" 4538. Contato: 5 modelos, só "Atribuir Contatos ao Responsável (Claude)" roda ao criar. |
| V-50 | Negócio Distribuído (2274) vivo com 4 BizProc (B1 §1.9) | CONFIRMADA (com acréscimo) | Além dos BizProc, 3 etapas com robô na 2274, e o robô 736 do Negócio cria cartão nela. |
| V-51 | "Gestão de acesso / quem pode o quê" — não estava no estudo | NOVO | `ACESSOS-TELAS.md`: só 3 papéis no CRM; 20 das 23 seções sem papel; papéis de rascunho ("Nome da função", "TESTE ARTES 16/10", "TESTE JUCA"). |
| V-52 | Responsáveis fixos de robô: Heloisa Santos (Coord. Arte-Criação), Abner Pereira (Coord. TI/Processos), Joaquim (Diretor) (B2 achado 7) | CONFIRMADA (ampliada) | Também aparecem fixos nos robôs: Deive Silva (Coord. Gravação), Andressa Galvão (Coord. Logística), Matheus Santos (Coord. Arte-Final), Gabriel Junão Souza (Coord. Expedição-Entrada), Thais Oliveira (Coord. Triagem), Amanda Lima (Coord. Compras), Engel Oliveira (Analista de Compras), Danila Silva (Diretora Financeiro, observadora da Ordem de Compra), Larissa Silva (Analista Financeiro) e o chatbot "Alê" como remetente das mensagens. |

## 3. O que não deu para conferir

- Se o **n8n inicia** algum dos 67 BizProc manuais por REST (`bizproc.workflow.start`): fora das telas do Bitrix.
- O **conteúdo** das regras R-01…R-16 que está dentro dos BizProc da API (a tela de robôs não mostra BizProc avulso; o disparo foi conferido).
- Contagens de uso (cartões, leads, ligações): não são de tela de automação.
- SPA 2280 "Automações | Execuções": a automação não está habilitada ("O componente não suporta esta entidade CRM").
- Drive, grupos de trabalho e lista nominal de administradores do portal (ver `ACESSOS-TELAS.md` §6).
