# MUDANCAS-E5 — Partes 8 e 8-B + anexo COBERTURA-DAS-FONTES (versão 1.1)

Editor: E5 · 06/12/2026 · arquivos: `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/08b-N8N-AUTOMACOES.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md` (novo).
Só leitura em fontes. Conferido por mim, além dos relatórios: `validacao/bx/templates.json` (170 BizProc, 156 "(Claude)"; 2406/3106/3162/4340/2942 ausentes; 4852 com 4h/24h/48h), `bx/types.json` (1436 e 1424 não estão entre as 124 SPAs), `validacao/n8n/wf_cotacao_log.json` (6 transportadoras, webhook sem autenticação), README dos planos do dono (D3, D8, D9, D13, D14, D26, D27, D29, RN-24, regra 16, §8), `claude-planos-12-n8n.md` (N8-01, N8-02) e `claude-planos-13-Bitrix24.md` (BX-07..BX-10, BX-14). Nenhum valor de segredo foi copiado.

## Parte 8 (08-BITRIX24-DE-PARA.md)

| Trecho | Antes → depois | Origem |
|---|---|---|
| Nota de fonte | "Ainda não verificados: … 5 BizProc nunca abertos" → os BizProc 2406/3106/3162/4340/2942 não existem entre os 170 (trocados, ex.: 4530 no lugar do 2406); robôs do Orçamento e de tarefas/listas continuam SEM PROVA porque a API devolve lista vazia, e só a tela do portal mostra | V6 B-01, B-05 |
| 8.1 cadeia | "Visão 360º … (linha do tempo completa, sem uso)" → "(…, desenho)" | Brief regra 1 |
| 8.1 totais | + 156 de 170 BizProc reescritos por IA em nov/2026; 5 "ZZ Sonda" de teste (plano manda excluir, BX-08) | V6 B-02 |
| 8.1 (novo) | + robôs do Orçamento 4776, 4840, 4526/4528, 4504 e **4852 (prazo de 4/24/48 h)**, ligado à decisão plano-D3 (cadência 4h/24h/48h no Champions) | V6 B-03, B-04 |
| 8.1 (novo) | + ordem real do funil Planejamento da Gravação (Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado) e o funil curto das técnicas de apoio | V6 B-08, B-12 |
| 8.1 (novo) | + aviso de defeito de desenho no funil 42 ("Em Transporte \| Cliente" como fracasso, depois de Entregue) | V6 B-07 |
| 8.2 | + linha "Prêmios e ranking automáticos (n8n + Bitrix) → Champions (plano-D24)" | V5-34 |
| 8.2 | + linha "Separação anti-fraude 1436 (Compras) / 1424 (Financeiro CP) → Supply + Finance", com a ressalva de que as duas SPAs não existem mais entre as 124 (a 1436 virou o funil PIX da 1136 + OC 2216) | V6 A-15; anexo §2.3; `bx/types.json` |
| 8.2 | "Homologação 1632" → "funil Homologação (1632) da SPA 2212"; "1810" → "SPA 1810 Validação \| Transporte" | V6 B-09 |
| 8.2 | Limpeza saiu da linha do DP → nova linha "Limpeza → nenhum (fora do escopo)" | V3 C-09 |
| 8.2 | Bot Lia → Fator X com plano-D13/plano-D27; + linha dos usuários-robô do Bitrix → Fator X ou desativar | V3 L-07; README §7 |
| 8.2 | + nota de fontes das linhas novas e a regra "Compras só paga fornecedor com autorização do Financeiro" (README §4.1) | V6 A-15 |
| 8.3 item 4 | + plano-D29 (portar as 5 linhas para o Hello) | README §7.1 |
| 8.3 item 6 | "Régua … follow-up com prazo — só desenho" → só desenho, **exceto** o prazo de retorno 4/24/48 h, que existe (BizProc 4852) | V6 B-03 |
| 8.3 item 7 | "Motivo de perda — não existia" → não foi construído no Bitrix, mas o dono já tinha a lista (Valor, Prazo, Atendimento, Desistiu) | V6 A-03 |
| 8.3 item 9 | "Formalização … existia em 2025 e foi removida" → saiu do funil, mas é feita desde set–out/2026 por e-mail + n8n + Painel Financeiro (RN-24) | V5-07 |
| 8.4 abertura | "funções … em 10 repositórios" → "12 sistemas têm alguma ligação com o Bitrix" (10 com funções, Fuxico e Design via n8n; Hello só lê) | V3 C-03 |
| 8.4 tabela | Fast "(falha em silêncio)" → "sem chaves configuradas…" com `sistemas/Fast_Gravacoes_V2.md:387`; Hello "(só leitura)"; + linhas Fuxico e Design | V3 C-03 |
| 8.4 | "um script cria negócios a cada 2 s" → registrado no plano, mas não aparece na conferência ao vivo (75 alterados em lote, nenhum criado) | V3 S-05 |
| 8.4 | "plano D13" → "plano de desligamento do Bitrix (doc 13, item BX-14); decisão plano-D9 e DD-02" | V3 E-01; brief regra 2 |
| 8.4 (novo) | + "Segurança, pode começar já": BX-07 a BX-10 (com OK do dono) | README §8; plano 13 |
| 8.5 método | + métodos usados na V6 (`crm.category.list`, `crm.status.list`, `bizproc.*`, `crm.automation.trigger.list`) e onde estão as saídas | V6 §4 |
| 8.5 departamentos | + "Estoque e Tiragem" é erro de digitação no Bitrix | V3 I-08 |
| 8.5 movimento | "Sim — kanbans de processo parados" → "especificação congelada; pelo critério do dono não é falha" | Brief regra 1; V3 (critério) |
| 8.5 tabela | + 3 linhas: BizProc (170 / números inexistentes / 4852), robôs e gatilhos (só a tela do portal mostra), ordem do funil da Gravação | V6 B-01, B-05, B-08 |

## Parte 8-B (08b-N8N-AUTOMACOES.md)

| Trecho | Antes → depois | Origem |
|---|---|---|
| Abertura | + 135 ativos; **11 fluxos lidos nó a nó** (3 na 1.0 + 8 na V6); os outros só pela lista | V6 §4 |
| Retrato de uso | "desde 04/12 20h … os fluxos do processo não rodaram" → 17h de Brasília (20h UTC); conector vê só 80 dos 135 ativos (Lalamove, NF, Aprovação, VALE RH fora); não ter execução não é falha | V6 C-03; brief regra 1 |
| Falhas | "XBZ parada desde 04/12" → "erro na sincronia da XBZ desde 04/12" | Brief regra 1 |
| P07–P10 | GIFTS-STORE: cria na SPA 2272, apaga anteriores, CIF/FOB, modo teste → usuário 1 | V6 C-06 |
| P20 → nova linha P24/P32 | `Aprovação Peça Piloto Grupo Bitrix` saiu da P20 e foi para "P24/P32 Peça piloto" (Supply e Fast) | V6 C-05 |
| P21–P22 | "Cancelar Pedido XBZ/SPOT" → "Cancelar Pedido XBZ via Bitrix24 (só XBZ)" | V6 C-08 |
| P26–P27 → nova linha P35 | `Cotação Automatica LOG` saiu do frete de entrada; nova linha P35: já cota em 6 transportadoras (Rodonaves, Jamef em homologação, Braspress, FedEx, Total Express, Melhor Envio), sem WhatsApp; Loggi herda (plano-D14) | V6 C-04, C-07; `n8n/wf_cotacao_log.json` |
| Pessoas | + vale: pedido pelo Zapp/Fator X, Finance processa (plano-D26) | README §7 |
| Comunicação | + plano-D13 e plano-D27 | README §7 |
| Gestão | "painel de diretoria (Parte 10)" → "(DD-08, Parte 10)" | Brief regra 2 |
| Regra da migração 4 | "decisão D11" → "decisão DD-24 (congelar mudanças de processo no Bitrix)" | V3 E-02 |
| Regra da migração 5 (nova) | Troca de fluxo que roda de verdade: sistema novo em modo sombra por 5 dias úteis com relatório de comparação (README §3 regra 16) | README |
| Fluxos lidos | Título "três fluxos-chave" → "fluxos lidos nó a nó (11)"; + tabela com resumo dos 8 fluxos da V6 (os pontos que não pude conferir ficaram NÃO VERIFICADO) | V6 §3, C-04..C-08 |
| Alerta | "pelo menos um fluxo (Rodizio…)" → seção "Alertas de segurança": webhook do Bitrix aberto nos **8 de 8** fluxos lidos (4 códigos), lista de fluxos e nós (só nomes); senhas/tokens de transportadoras e XBZ (nomes dos nós); webhooks públicos sem autenticação; contexto da auditoria do dono (N8-01: 89/89 sem autenticação; N8-02: 19 códigos em 159 fluxos); ação e "pode começar já" com OK do dono | V6 C-01, C-02; plano 12 |

## Anexo COBERTURA-DAS-FONTES (novo)

Montado a partir de: "Fontes lidas" de V1..V6; V5 §4; V6 §4 e `validacao/srv/*`; `ls` e seções de fontes dos 35 dossiês; inventário do servidor `ps/srv-inv.txt` (957.065 arquivos) e `ps/srv-docs.txt`; cópias em `ps/copias/`; contagem das pastas de `~/Acervo-IA` e `~/Acervo-IA/LEIAME.md`; saídas do Bitrix (`validacao/bx/`) e do n8n (`validacao/n8n/`).
Números principais: **2.018 documentos de planejamento** no servidor, **518 lidos ou citados (26%)** e **1.500 não lidos**, com as maiores pastas não lidas e o motivo; 35.776 documentos em `90 - Código` e as pastas operacionais/pessoais excluídas de propósito; Acervo por pasta (sistemas 30/35, assuntos 9/29, projetos ~103/357 por conta, memórias, conversas, NotebookLM 3/22, backups crus = origem); Bitrix (124/27/170, métodos, robôs do Orçamento SEM PROVA); n8n (253, 11 nó a nó, 242 pela lista, 55 ativos invisíveis ao conector).
Método de "citado": nome do arquivo no texto do manual, dos dossiês e das validações, ignorando nomes genéricos. É indicativo, e o anexo diz isso.

## Achados que NÃO apliquei (e onde pertencem)

| Achado | Motivo |
|---|---|
| V6 A-01 (faturamento pelo Closer depois da entrega), A-02 (crédito 30%), A-04, A-08, A-12, A-17, A-19, B-06 | Parte 3 (jornada) |
| V6 A-05, A-06, A-07, A-09, A-10, A-11, A-13, A-14, A-18, B-10, B-11 | Partes 4/5 (departamentos e colaboradores) |
| V6 A-16 (segurança do Bitrix: 2 fatores, IP) | Parte 9.6 |
| V6 A-20 (histórico do projeto Bitrix 2025) | Opcional; não acrescentei para manter o diff mínimo |
| V6 C-05, segunda metade (corrigir "peça piloto não existe" em P32) | Parte 3 |
| V6 C-04, linha 3434 (Loggi "[PLANEJADO]" para Jamef/Braspress/Total Express) | Parte 7 / ficha do Loggi (catálogo A). Na 8-B já está escrito que a cotação existe no n8n |
| V3 C-13 ("Importante sobre HOJE": exceção Bitrix e n8n ao vivo) | Capítulo 00 |
| V3 E-07 (incluir a 8-B e o Glossário no "Como ler") | Capítulo 00. Sugiro incluir também este anexo novo |
| V3 L-02 (ficha do Painel Financeiro) e L-09 (glossário: n8n, webhook…) | Capítulo A / Capítulo 10 |
| V3 E-01 (renomear D-xx para DD-xx na Parte 10) | Capítulo 10; usei DD-02, DD-08 e DD-24 supondo a mesma numeração |
| V5-34 (valores de remuneração e prêmios) | Parte 4.3. Na 8.2 entrou só a linha de destino (Champions, plano-D24) |
| CONFLITO NAS DECISÕES DO DONO | Nenhum novo nas Partes 8/8-B |

## Pontos para o editor da Parte 10 / revisão final
- A Parte 10 (DD-02) ainda cita "plano D13". O doc 13 é o **plano de desligamento** do Bitrix, e a decisão do dono sobre o arquivo só-leitura é a **plano-D9** (README §7, 26/11). No README, D13 é "Lia no Fator X". Escrever "plano-D13" para o desligamento estaria errado.
- Divergência entre fontes, não resolvida: o README fala em "~200 robôs de etapa lidos na tela" e o manual 8.1 em "20 robôs de etapa em 14 funis". Registrada no anexo §6.
