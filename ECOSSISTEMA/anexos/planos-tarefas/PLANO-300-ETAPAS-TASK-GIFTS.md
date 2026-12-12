# Plano de 300 etapas — o que é de tarefas no Task Gifts V2 e como reaproveitar no ecossistema

Data: 12/12/2026 · Repositório analisado: Task Gifts V2, main `e570b96` (somente leitura) · Destino: promo-tarefas 0.15.1 (fonte única, copiado em cada sistema) e a camada de pontos do Task Gifts.

Regra que guia o plano (DD-88): o Task Gifts não é sistema de tarefas, só dá e tira pontos. Por isso nada é copiado direto em cada sistema: o que vale entra no promo-tarefas e chega aos sistemas pela cópia controlada, ou fica na camada de pontos do Task Gifts.

## Resumo

- **Inventário:** 375 itens de tarefa encontrados no Task Gifts (banco, funções, lógica de tela, telas, regras na doc, testes e dados), todos conferidos por um segundo agente.
- **Situação dos itens:** 204 em uso, 62 parciais, 86 parados (existem sem ninguém chamar), 17 só na documentação, 6 já removidos.
- **O que fazer com eles:** 2 copiar como está, 77 adaptar, 136 levar só a ideia, 160 descartar com motivo.
- **Etapas:** 300 — 92 adaptam, 72 levam só a ideia, 73 constroem o que falta, 62 descartam, 1 copia. Estado: 255 a fazer, 14 parciais, 1 feita, 30 dependem de decisão do dono.
- **Dado a migrar:** quase nenhum — o banco de produção tem cerca de 8 perfis e 0 tarefas.

## Índice dos blocos

| Bloco | Etapas | Nº | Tema |
|---|---|---|---|
| RT-00 | 14 | 1–14 | Decisões do dono e saneamento da documentação antes de construir |
| RT-01 | 22 | 15–36 | Limpeza dos restos mortos de tarefa (Bitrix, API externa, webhooks de tarefa) e extração das ideias úteis (RB-207) |
| RT-02 | 20 | 37–56 | Contrato do fato de tarefa e caixa de entrada de pontos no Task Gifts (complementa C-01, etapa 164) |
| RT-03 | 28 | 57–84 | Regras de pontos por tarefa portadas para a camada de pontos lendo tarefa.concluida/cancelada/reaberta (complementa C-02, C-04, C-06) |
| RT-04 | 20 | 85–104 | Tabela de faixas de bônus e penalidade, débito por atraso e extrato com contestação (complementa C-03, C-05, C-07, C-12) |
| RT-05 | 22 | 105–126 | Modelos de tarefa por cargo viram regras recorrentes no sistema dono, via promo-tarefas (complementa A-32, A-33, etapa 171 C-08) |
| RT-06 | 20 | 127–146 | Checklist, aprovação e devolução para retrabalho no motor promo-tarefas (complementa A-06, A-26, A-28) |
| RT-07 | 16 | 147–162 | Ações de outros módulos que são tarefas de verdade: PDI, 1:1, plano 5W2H, postmortem, feedback 360 |
| RT-08 | 26 | 163–188 | Telas, padrões de UI, hooks e validações levados ao front do promo-tarefas (complementa A-06, A-07, A-12, A-33, A-34) |
| RT-09 | 10 | 189–198 | Avisos de tarefa pela central de avisos do Zapp (DD-80) e no celular |
| RT-10 | 28 | 199–226 | Jogos e indicadores do Task Gifts que consomem tarefa concluída (guerra, chefão, cartas, bingo, raspadinha, ranking, potencial, competência) |
| RT-11 | 22 | 227–248 | Missões ligadas a conjuntos de tarefas no Task Gifts (complementa etapa 172 C-09) |
| RT-12 | 24 | 249–272 | Testes a portar e a reescrever: casos de borda do consumidor, teste de banco e testes de tela do motor |
| RT-13 | 28 | 273–300 | Distribuição via vendor-sync, Zapp 'Minhas tarefas', Task Gifts como último elo, verificação e desligamento do legado |

## Decisões pendentes do dono

- **1. Fechar a DEC-15 com o dono e deixar um texto só para o TG-01** — Hoje o manual diz três coisas diferentes sobre o Task Gifts. A DEC-15 pergunta se ele 'confirma' o TG-01, o capítulo do Task Gifts manda 'continuar ou aposentar' e o anexo de tarefas diz que a decisão 'reabre' o TG-01. O dono responde uma vez: o Task Gifts continua só para dar e tirar pontos a partir de tarefa concluída, cancelada ou reaberta, sem 
- **7. Registrar que meta/OKR não é tarefa e que a ação de uma meta vira tarefa ligada** — Meta continua no Task Gifts como resultado a alcançar, com progresso e prazo próprios. O que alguém precisa fazer para chegar lá vira tarefa no sistema do time, com vínculo à meta. Isso evita um terceiro cadastro de tarefa e deixa claro onde está cada coisa.
- **8. Perguntar ao dono se o combo multiplica ponto de tarefa** — O chefão do Task Gifts já sabe receber dano de tarefa com multiplicador limitado a 3x, e o combo do dia já tem faixas de 1x a 3x. Se ninguém decidir antes, a camada de pontos pode multiplicar ponto de tarefa sem querer, ou deixar de multiplicar quando o dono esperava. O dono decide se o combo e o multiplicador valem para ponto de tarefa.
- **10. Decidir com o dono os pontos de coexecutores e da troca de responsável** — Define em linguagem simples: numa tarefa feita a três, cada um ganha o valor cheio, uma parte, ou só o responsável? E se o chefe passa uma tarefa atrasada para outra pessoa, o atraso de antes fica com quem estava. Sem essa resposta, o consumidor paga de um jeito que alguém vai achar injusto.
- **57. Aprovar com o dono os valores de partida dos pontos por tarefa** — O dono aprova, como teste revisável (decisão 4 da análise), quanto vale uma tarefa: no prazo 50 XP e 25 moedas; atrasada com desconto de 25 XP e metade das moedas. Junto, corrige um erro escondido no rascunho antigo: a tarefa atrasada era descontada duas vezes (com modelo: recompensa menos 2x o desconto; sem modelo: ganhava 25 e perdia 25, líquido 
- **58. Decidir o que acontece com o desconto que passaria de zero** — Hoje o saldo para em zero e o resto do desconto some sem registro, o que impede conferir saldo contra extrato. O dono decide se o resto é perdoado (mas fica escrito no extrato) ou fica devido para o próximo ganho. Também decide se o estorno de uma tarefa reaberta pode baixar o nível da pessoa (hoje o nível nunca desce).
- **59. Confirmar que retrabalho e rejeição não mexem em pontos até a devolução existir** — O Task Gifts antigo tirava 50 XP no retrabalho e todo o XP na rejeição, mas a tarefa devolvida ficava presa (o colaborador não conseguia entregar de novo). O dono confirma que, por enquanto, só existem pontos de conclusão e estorno; retrabalho e rejeição só pontuam quando a devolução com motivo existir no motor (RT-06) e ele aprovar os valores.
- **72. Deixar retrabalho e rejeição sem pontos até a devolução existir** — Enquanto o motor não publicar a devolução com motivo, o consumidor trata toda reabertura só como estorno e não desconta retrabalho. Quando o RT-06 entregar a devolução, os valores de retrabalho/rejeição entram como linha da tabela de valores aprovada pelo dono.
- **85. Decidir com o dono o valor de cada faixa de atraso por dia útil** — O dono recebe uma folha de proposta e escolhe quanto custa cada dia útil de atraso: dia 1 (vencido), dia 2 (atrasado), 3 a 9 (risco iminente), 10 a 14, 15 a 29 e 30 ou mais. As 6 faixas antigas (25/50/75%, retrabalho 50/100%, incompleta 100%) e os números do formulário de cargo entram só como ponto de partida. Sem essa decisão nenhum ponto é tirado
- **86. Decidir teto por tarefa, teto diário de desconto e janela de reincidência** — O dono define três limites: o máximo que uma tarefa pode valer ou tirar, o máximo que uma pessoa pode perder num dia e por quantos dias um atraso anterior conta como reincidência. Isso evita que uma pessoa com muitas tarefas vencidas zere o saldo numa manhã e dá prazo claro ao 'x1,5'.
- **105. Decidir como a prioridade 'crítica' do modelo vira prioridade do promo-tarefas** — O dono escolhe se a 'Crítica' do Task Gifts vira 'Urgente' no promo-tarefas ou se a lista muda (matriz de Eisenhower da pendência A187). Sem essa decisão a rotina de um cargo pode nascer com a urgência errada no quadro do time.
- **106. Decidir o prazo em horas úteis por frequência e o destino da duração estimada** — O prazo do modelo é '24 horas corridas', o que faz a rotina de sexta vencer no sábado. O dono confirma a régua proposta: diária vence no fim do expediente do dia (10 h úteis), semanal em 40 h úteis (sexta 18:00, como na etapa 171), mensal conforme a ficha do cargo; e confirma que a duração estimada fica no modelo só como informação (não vira prazo 
- **127. Levar ao dono as 6 decisões de conferência, retrabalho e dupla aprovação** — Antes de construir, o dono escolhe: (1) quais tarefas passam por conferência de quem pediu (recomendado: tarefa atribuída por outra pessoa sim, tarefa de regra só quando a regra marcar, tarefa própria nunca); (2) prazo da conferência antes do aceite automático (recomendado: 2 dias úteis); (3) desconto do retrabalho (recomendado: o do Task Gifts, 1ª
- **147. Decidir com o dono o sistema dono de cada uma das cinco estruturas (PDI, 1:1, 5W2H, postmortem, feedback 360)** — Hoje há cinco listas de combinados com prazo e responsável soltas em telas do Task Gifts, e dois documentos do plano se contradizem: a etapa 146 (B6-11) manda PDI e ações do 1:1 virarem tarefa no DP V3, e a etapa 172 (C-09) diz que PDI e plano de clima ficam no Task Gifts. Sem essa decisão, ninguém sabe onde a tarefa nasce nem quem cobra.
- **152. Transformar a ação de PDI em tarefa 'acao_pdi' no sistema dono do PDI** — A ação do plano de desenvolvimento (curso, projeto, mentoria) passa a ser tarefa do colaborador com prazo, cobrada no 'Minhas tarefas' e no quadro do chefe, em vez de lista parada numa tela que ninguém avisa. Só vale se a RT-07-01 decidir que PDI sai do Task Gifts.
- **153. Trocar o aviso e o painel de 'PDI vencido' pela régua de prazo padrão do motor** — O texto 'sua ação do PDI vence em N dias' existe mas nada o envia, e o painel de vencidas só olha o Task Gifts. Com a ação virando tarefa, o aviso antes do prazo, o atraso e a lista de vencidas para o gestor saem do motor, iguais a qualquer tarefa.
- **154. Transformar cada combinado do 1:1 em tarefa atribuída pelo chefe** — O combinado da conversa chefe-colaborador deixa de ser uma linha num JSON sem dono e sem aviso e vira tarefa com responsável, prazo e cobrança. O cartão do 1:1 continua mostrando 'x de y ações concluídas', agora contando as tarefas.
- **155. Transformar o item do plano 5W2H em tarefa do responsável, com o 5W2H como campos e checklist** — Hoje o responsável por um item do plano nem enxerga a própria tarefa (a regra de acesso só libera o dono do plano). Como tarefa, quem ficou com o item a vê, recebe aviso e é cobrado no prazo; o dono do plano acompanha pelo quadro.
- **156. Converter os três geradores de plano de ação em regras de pacote no sistema dono** — Fator de clima ruim, risco NR-1 alto ou manifestação da ouvidoria passam a abrir sozinhos, no servidor, o pacote de tarefas do modelo (playbook), cada uma com responsável certo e prazo escalonado, sem depender de alguém clicar no navegador.
- **157. Transformar a ação de postmortem em tarefa 'acao_postmortem' no sistema dono do monitoramento** — Depois de um incidente, cada ação de acompanhamento vira tarefa do time de TI com responsável avisado, prazo e cobrança; hoje só o admin vê e o responsável nunca sabe que tem algo vencendo.
- **159. Transformar o pedido de feedback 360 com prazo em tarefa para quem avalia, fechada pela resposta** — Quem foi convidado a avaliar um colega recebe uma tarefa com prazo e aviso; ao enviar a avaliação, a tarefa fecha sozinha. Hoje o prazo é só um campo e 8 pedidos estão parados sem ninguém cobrar.
- **161. Registrar o descarte do que fica no Task Gifts como gestão de pessoas e tirar o XP que é exibido e nunca pago** — Para o que o dono decidir manter no Task Gifts, fica escrito que aquilo não é tarefa (não gera ponto de tarefa, não entra em missão como tarefa, não tem varredura de atraso), evitando contar em dobro. E o XP mostrado nas telas, que nunca é pago (RH-12), some, para ninguém esperar pontos que não vêm.
- **163. Decidir com o dono se a tarefa em digitação deve sobreviver ao fechar a aba** — Hoje, no promo-tarefas, o rascunho da Nova tarefa fica só na memória (rascunhoDaCaptura.ts:24-39): se a pessoa fechar a aba ou der F5, perde o que digitou. O Task Gifts guarda o rascunho no navegador, com versão do formato e validade de 7 dias, e oferece 'retomar'. O dono decide se quer esse recurso. Vale pouco, porque a tarefa é curta, e há o risc
- **184. Gravar o rascunho da Nova tarefa no navegador com versão e validade de 7 dias, se o dono aprovar** — Se aprovado na RT-08-01, o que a pessoa digitou na Nova tarefa volta ao reabrir, mesmo depois de fechar a aba, por até 7 dias. Rascunho de formato antigo é ignorado e criar a tarefa apaga o rascunho.
- **189. Fechar com o dono quem manda cada aviso de tarefa e quem entrega** — Sem essa decisao, a mesma tarefa pode gerar dois avisos (um do sistema dono, outro do Task Gifts) ou nenhum. A etapa fecha tres pontos com o dono: (1) a DD-80, ainda pendente, vira 'o Zapp entrega todos os avisos, cada sistema so gera'; (2) 'Tarefa atribuida a voce' e gerado pelo promo-tarefas no sistema dono da tarefa; (3) 'Voce ganhou/perdeu X po
- **196. Decidir com o dono o efeito da prorrogação de prazo sobre o débito já lançado** — Responde: se o chefe dá mais 3 dias a uma tarefa que já está 2 dias atrasada, os 2 débitos ficam ou são devolvidos? Isso impede a prorrogação de virar borracha de penalidade e mantém o chefe responsável pelo que aprova.
- **199. Levar ao dono a ficha de decisões dos jogos por tarefa** — Antes de religar qualquer jogo, o dono responde numa folha só: o combo (até 3x) multiplica o dano de tarefa? Mantém 10/5 na guerra, 3 cartas e 10 de dano? Quer raspadinha por tarefa? Prêmio de jogo é estornado quando a tarefa é reaberta, ou só não se repete? Enquanto não ligar, as telas escondem a menção a tarefa ou continuam como estão? Sem essas 
- **209. Conceder raspadinha por tarefa no servidor, se o dono quiser** — A tela diz 'conclua tarefas para ganhar raspadinhas', mas nenhum caminho concede isso. Se o dono quiser o prêmio, ele nasce no servidor junto com os outros efeitos. Se não quiser, o texto deixa de prometer.
- **227. Decidir com o dono as regras da missão que se cumpre por tarefas** — Fecha as escolhas que mudam o resultado antes de construir: a missão continua como jogo no Task Gifts e cada passo vale 'N tarefas concluídas do tipo X (ou do sistema Y) até a data Z'. Decide quatro pontos em aberto: XP por etapa (pagar de verdade ou tirar da tela; recomendado tirar), prazo em dias e limite de participantes (aplicar no banco ou rem
- **286. Destravar o cartão RB-190 e corrigir a documentação da assinatura** — Reescreve o RB-190 para o caminho escolhido: o Task Gifts lê direto de cada sistema dono, e não 'do Zapp numa assinatura única'. Com isso o cartão deixa de depender do RB-026. Com a DEC-15 confirmada, o cartão passa de 'travado' para 'entregue'. Efeito: a documentação deixa de mandar a TI construir um caminho errado.

---

## Bloco RT-00 — Decisões do dono e saneamento da documentação antes de construir

_Efeito no negócio: ninguém constrói em cima de texto contraditório. Fechar a DEC-15 (Task Gifts só pontua; unificar 'confirma' x 'reabre' o TG-01) e corrigir MANUAL 4643/4672/6877 (fichas de cargo e Eisenhower 'no Task Gifts'), 4003 (herança do n8n que cria tarefas) e 7703 ('tarefas internas'), alinhando tudo à DD-88. Registrar as decisões pendentes que travam os blocos seguintes: valores iniciais de pontos (partindo das 6 faixas semeadas e do padrão 50 XP/25 moedas), se o combo do chefão vale para ponto de tarefa, quem é dono de PDI, 1:1, clima/NR-1, postmortem e feedback 360, e o aviso ao dono de que a guerra hoje oferece a métrica 'tarefa concluída' sem nada que a alimente. Documentar que não há dado de tarefa a migrar (0 tarefas, 0 fichas, 0 modelos) e nenhum job agendado de tarefa. Fixar vocabulário ('missão', não 'quest') e anotar os docs do Task Gifts que descrevem código de tarefa morto (Bitrix órfão, task_scores, RPCs sem chamador) para atualizar quando o código sair; registrar que o design system e o padrão de 3 camadas são só referência._

### 1. Fechar a DEC-15 com o dono e deixar um texto só para o TG-01  `RT-00-01`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Hoje o manual diz três coisas diferentes sobre o Task Gifts. A DEC-15 pergunta se ele 'confirma' o TG-01, o capítulo do Task Gifts manda 'continuar ou aposentar' e o anexo de tarefas diz que a decisão 'reabre' o TG-01. O dono responde uma vez: o Task Gifts continua só para dar e tirar pontos a partir de tarefa concluída, cancelada ou reaberta, sem guardar, criar nem aprovar tarefa. Com isso ninguém começa a construir tarefa dentro do Task Gifts.

- **De (Task Gifts):** docs/estado/03-hooks-services-lib.md:444-457 (complete_task_score e apply_task_penalty sem chamador); docs/estado/02-componentes.md:309-311 (cargos e modelos por cargo parados)
- **Para:** promo-ecossistema-docs/_fonte/capitulos/ (fonte editável): 00-CAPA-E-VISAO-GERAL.md:318; A-CATALOGO-DE-SISTEMAS.md:2161, 2170, 2182; 10-DECISOES-E-GLOSSARIO.md:148 (DEC-15); anexo-TAREFAS-KANBAN-CALENDARIO.md:407; anexo-PLANO-REPLICACAO-BITRIX.md:327 (RB-190) e :480 (DEC-15 'reabre o TG-01'); anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md:298. Depois rodar _fonte/scripts/montar-v1.4.sh para regenerar ECOSSISTEMA/ (MANUAL-ECOSSISTEMA-PROMO-BRINDES.md, capitulos/ e anexos/).
- **Como:** Levar ao dono a pergunta da DEC-15 com a prova de que o Task Gifts não tem nenhuma regra de tarefa viva (RPCs sem chamador, 0 cargos). Gravar a resposta com data na tabela 10.2.6 da fonte (10-DECISOES-E-GLOSSARIO.md:148). Reescrever as 9 passagens listadas no destino para a mesma frase, ligada à DD-88: 'TG-01 resolvido pela DEC-15: o Task Gifts só pontua'. Em seguida, regenerar o manual com o script de montagem.
- **Regra de negócio:** O Task Gifts não é sistema de tarefas. Só lê tarefa.concluida, tarefa.cancelada e tarefa.reaberta para lançar pontos (DD-88, item f).
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, Zapp Web V2, doc do ecossistema
- **Pronto quando:** A DEC-15 aparece como aprovada, com data, em 10-DECISOES-E-GLOSSARIO.md e no MANUAL regenerado. Uma busca por 'TG-01' em _fonte/capitulos e em ECOSSISTEMA/ não traz mais 'continuar ou aposentar', 'reabre' nem 'DEC-15 pendente'. O script de montagem termina sem erro.
- **Itens do inventário:** I322

### 2. Alinhar a seção 2.7 do anexo de tarefas ao contrato v2 e à DD-88  `RT-00-02`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

A seção 2.7 diz que o Task Gifts recebe 'uma assinatura só, vinda do Zapp' e manda 'recuperar task_scores e position_task_templates'. Só que o contrato v2 do promo-tarefas manda o evento direto do sistema dono, sem passar pelo Zapp, e os modelos por cargo saem do Task Gifts (etapa 171, C-08). Corrigir o texto evita montar a ponte errada e evita reviver a tabela de modelos.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-30 (position_task_templates, que o anexo manda 'recuperar')
- **Para:** promo-ecossistema-docs/_fonte/capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:289-294 (§2.7) e :383 (onda 6); anexo-PLANO-REPLICACAO-BITRIX.md:327 (RB-190, que também diz 'do Zapp'); regenerar com _fonte/scripts/montar-v1.4.sh. Referência: promo-tarefas/contratos/eventos/tarefa.concluida/v2.json:5, tarefa.cancelada/v2.json:5 e tarefa.reaberta/v1.json
- **Como:** Reescrever os itens 1 e 4 da seção 2.7 e a linha 6 da tabela da linha 383: o evento vem direto de cada sistema dono, o Task Gifts também lê tarefa.reaberta, e quem guarda o efeito de cada tarefa é a camada de pontos (etapa 164, C-01, e bloco RT-02). Tirar 'recupera position_task_templates'.
- **Regra de negócio:** O consumidor de pontos recebe o fato direto do sistema dono e nunca recalcula atraso. Vale o evento de maior versao_dono para cada tarefa_dono_id.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** Nem a §2.7 nem o RB-190 dizem mais 'vinda do Zapp' ou '(do Zapp)', e a §2.7 não diz mais 'recupera position_task_templates'. A §2.7 cita os contratos tarefa.concluida/v2, tarefa.cancelada/v2 e tarefa.reaberta/v1 e as etapas 164 e 171. O manual está regenerado.

### 3. Corrigir no manual as fichas de cargo que apontam para modelos 'no Task Gifts'  `RT-00-03`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

O manual diz que as 16 fichas de cargo de 2024 são a carga inicial dos modelos de tarefa por cargo no Task Gifts e lista um 'motor de tarefas' do Task Gifts como parcial. Pela DD-88, a rotina de cada cargo vira tarefa recorrente no sistema do time, montada pelo promo-tarefas. Sem a correção, alguém pode carregar as fichas na tabela morta do Task Gifts.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-30 (position_task_templates, 0 linhas e sem gerador); docs/estado/02-componentes.md:311 (PositionsManager)
- **Para:** promo-ecossistema-docs/_fonte/capitulos/05-COLABORADORES.md:190 ('Ficha do cargo', na tabela da Parte 5, não no glossário) e A-CATALOGO-DE-SISTEMAS.md:2150-2151 ('Motor de tarefas — complemento' C1-B-01 e C1-B-10, na ficha do Task Gifts), que passam para a ficha do promo-tarefas (A-CATALOGO-DE-SISTEMAS.md:2649); regenerar o manual
- **Como:** Na linha 4643, trocar 'no Task Gifts' por 'regras recorrentes no sistema dono do cargo, via promo-tarefas (etapa 171, C-08; bloco RT-05)'. As linhas 6876 e 6877 passam do capítulo do Task Gifts para o motor do promo-tarefas, com 'descartado no Task Gifts' na tabela de módulos dele.
- **Regra de negócio:** Modelo de tarefa por cargo mora no sistema dono, com o cargo vindo do DP V3. O Task Gifts só pontua o que esse modelo gerar.
- **Sistemas beneficiados:** promo-tarefas, DP V3, Task Gifts V2, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** Em _fonte/capitulos, nenhuma linha diz que as fichas de cargo ou os modelos de tarefa ficam no Task Gifts. 05-COLABORADORES.md:190 e o complemento C1-B-10 (agora na ficha do promo-tarefas) citam a etapa 171 (C-08). O manual está regenerado.
- **Itens do inventário:** I322

### 4. Tirar do Task Gifts a matriz de Eisenhower e o meio de execução no manual  `RT-00-04`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

A régua de prazos do manual termina dizendo que a classificação de Eisenhower e o meio de execução (telefone, e-mail, WhatsApp, pessoalmente) ficam 'no Task Gifts'. A linha 6905 também compara as listas de prioridade com a do Task Gifts. Classificar a tarefa é dado da própria tarefa, então isso vai para o motor do promo-tarefas. A escolha de qual lista de prioridade vale sai da conta do Task Gifts.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:24 (prioridade low/medium/high/critical do modelo por cargo)
- **Para:** promo-ecossistema-docs/_fonte/capitulos/05-COLABORADORES.md:219 (régua de prazos) e A-CATALOGO-DE-SISTEMAS.md:2179 (classificação de tarefa); regenerar o manual. Referência: promo-tarefas/sql/promo_tarefas_modelo.sql:341 e :371 (prioridade low/medium/high/urgent)
- **Como:** Em 05-COLABORADORES.md:219, trocar 'no Task Gifts' por 'no cartão da tarefa (promo-tarefas, front do bloco RT-08)'. Em A-CATALOGO-DE-SISTEMAS.md:2179, tirar da comparação a lista do Task Gifts (baixa, média, alta, crítica) e registrar que o motor já usa low/medium/high/urgent. A decisão pendente da 10.2 passa a ser só como as listas do Vision360, do Projeto 2026 e a de Eisenhower se encaixam nesses 4 níveis. O motor não tem campo de quadrante de Eisenhower nem de meio de execução: se o dono quiser os dois, eles viram pedido de campo no promo-tarefas.
- **Regra de negócio:** Prioridade, classificação e meio de execução são campos da tarefa no sistema dono, e o Task Gifts não guarda nenhum deles.
- **Sistemas beneficiados:** promo-tarefas, Zapp Web V2, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** Uma busca por 'Eisenhower' no manual não traz 'Task Gifts' na mesma linha. A decisão de lista de prioridade aponta para o promo-tarefas.

### 5. Corrigir o destino do fluxo n8n que cria tarefas a partir do Cérebro  `RT-00-05`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

O manual põe como destino do fluxo cerebro-pend-bx01, que transforma pendências em tarefas do Bitrix para o dono, o 'Task Gifts V2 (DD-03) [A CONSTRUIR]' com a tabela de tarefas externas. Isso contraria a DD-88. A tarefa nasce no promo-tarefas do sistema dono e o Task Gifts não recebe tarefa de fora.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:66-70 (external_tasks, tabela vazia e sem entrada desde a remoção da external-api)
- **Para:** promo-ecossistema-docs/_fonte/capitulos/04-DEPARTAMENTOS.md:762 (linha do cerebro-pend-bx01 na tabela do n8n); conferir 08b-N8N-AUTOMACOES.md:428, que já descreve só o fluxo do Bitrix; regenerar o manual
- **Como:** Trocar o destino da linha 4003 por 'promo-tarefas, via tarefas-inbox (etapa 183, D-08)'. A observação diz que external_tasks do Task Gifts vai ser apagada no bloco RT-01.
- **Regra de negócio:** Toda tarefa criada por automação entra pela caixa de entrada do promo-tarefas do sistema dono, nunca pelo Task Gifts.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** A linha do cerebro-pend-bx01 aponta para o promo-tarefas e cita a etapa 183. Nenhuma linha da tabela do n8n tem o Task Gifts como destino de criação de tarefa.

### 6. Corrigir no manual a pergunta sobre 'tarefas internas' no Task Gifts  `RT-00-06`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

O item 3 da linha 7703 ainda diz que 'o dono decide só se o Task Gifts continua para tarefas internas que não pertencem a nenhum processo'. Com a DD-88 e a DEC-15, tarefa interna avulsa fica no quadro do time no próprio sistema e aparece no 'Minhas tarefas' do Zapp. A pergunta deixa de existir.

- **De (Task Gifts):** nenhuma
- **Para:** promo-ecossistema-docs/_fonte/capitulos/A-CATALOGO-DE-SISTEMAS.md:2974 (item 3, sobre as tarefas que o Bitrix cria por robô); regenerar o manual
- **Como:** Reescrever a frase final do item 3: as tarefas internas sem processo vão para o quadro do time no sistema dono (etapa 185, D-10, para as 107 avulsas abertas), e o Task Gifts só pontua.
- **Regra de negócio:** Tarefa avulsa também tem sistema dono. Se a pessoa cria a tarefa para si mesma, ela não gera ponto nem penalidade.
- **Sistemas beneficiados:** promo-tarefas, Zapp Web V2, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** O item 3 (A-CATALOGO-DE-SISTEMAS.md:2974 e o MANUAL regenerado) não diz mais 'o Task Gifts continua para tarefas internas' e cita a DD-88 e a etapa 185.

### 7. Registrar que meta/OKR não é tarefa e que a ação de uma meta vira tarefa ligada  `RT-00-07`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Meta continua no Task Gifts como resultado a alcançar, com progresso e prazo próprios. O que alguém precisa fazer para chegar lá vira tarefa no sistema do time, com vínculo à meta. Isso evita um terceiro cadastro de tarefa e deixa claro onde está cada coisa.

- **De (Task Gifts):** supabase/migrations/20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:6-60 (goals, key_results, goal_updates); supabase/migrations/20261123000000_create_goal_templates.sql:4-17; src/types/goals.ts:52-92; src/components/manager/AICopilotDashboard.tsx:105-115 (alerta de OKR em risco)
- **Para:** doc do ecossistema (anexo de tarefas, seção de fronteiras)
- **Como:** Escrever a fronteira no anexo (meta = resultado, tarefa = trabalho), o vínculo opcional tarefa→meta como campo de referência, e que o XP da meta não soma com o da tarefa.
- **Regra de negócio:** Concluir tarefa não fecha meta sozinho; o ponto da tarefa e o da meta são lançamentos separados.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** Anexo publicado com a fronteira e aprovado pelo dono na mesma rodada da RT-07-01.
- **Itens do inventário:** NOVO-08

### 8. Perguntar ao dono se o combo multiplica ponto de tarefa  `RT-00-08`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

O chefão do Task Gifts já sabe receber dano de tarefa com multiplicador limitado a 3x, e o combo do dia já tem faixas de 1x a 3x. Se ninguém decidir antes, a camada de pontos pode multiplicar ponto de tarefa sem querer, ou deixar de multiplicar quando o dono esperava. O dono decide se o combo e o multiplicador valem para ponto de tarefa.

- **De (Task Gifts):** src/test/bossBattle.simulation.test.ts:57-72 (tarefa dá 10 de dano, multiplicador inválido vira 1, teto de 3x); src/lib/bossBattle.ts:70 (regra do multiplicador); src/services/comboService.ts:18-22 (faixas do combo de 1x a 3x)
- **Para:** promo-ecossistema-docs/_fonte/capitulos/10-DECISOES-E-GLOSSARIO.md, nova subseção 10.2.12 'Pontos por tarefa no Task Gifts' (DEC nova); entrada dos blocos RT-03 e RT-10
- **Como:** Registrar a pergunta 'o combo do dia multiplica ponto e dano de tarefa? Se sim, com teto de 3x' com o caso de teste do chefão como exemplo. A resposta entra como regra no RT-03. Se for sim, o teste 'multiplicador sempre limitado' vai junto para o RT-12.
- **Regra de negócio:** Se a resposta for sim, o multiplicador fica sempre entre 1x e 3x, valor inválido conta como 1x e chefão derrotado não recebe dano.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** A DEC do combo está registrada com resposta sim ou não, e o RT-03 cita a resposta.
- **Itens do inventário:** I356

### 9. Converter os modelos de PDI e o gerador pelo 9-box em regra de pacote de tarefas  `RT-00-09`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o PDI tem dois jeitos de abrir várias ações de uma vez: um modelo cadastrado por categoria ou cargo, e um pacote fixo por quadrante do 9-box. Os dois gravam direto nas tabelas antigas. Com a troca, aplicar um modelo ou gerar pelo 9-box abre um pacote de tarefas 'acao_pdi' no motor, com prazo e responsável, igual aos planos de clima.

- **De (Task Gifts):** src/services/pdiGeneratorService.ts:17-170 (PDI_TEMPLATES por quadrante do 9-box; prazos escalonados de 30+15*i dias em :146-155); src/services/pdiService.ts:11,43-57,138-154 (applyTemplate copia actions_template sem prazo); supabase/migrations/20251225225354_ec3c2c74-d17b-41fd-a580-34d15f079b99.sql:80-95 (pdi_templates com actions_template e target_role)
- **Para:** promo-tarefas sql (regra de pacote da RT-07-04) no sistema dono do PDI; contrato com o tipo acao_pdi
- **Como:** Passar o conteúdo de PDI_TEMPLATES e de pdi_templates.actions_template para linhas de regra de pacote: título, tipo, prioridade e prazo relativo, com 30 dias mais 15 por posição como padrão do 9-box. A chave do pacote é plano+modelo, para que aplicar duas vezes não duplique.
- **Regra de negócio:** Aplicar o mesmo modelo duas vezes no mesmo plano não cria tarefas repetidas; o prazo de cada ação conta a partir da criação do plano.
- **Sistemas beneficiados:** sistema dono do PDI (RT-07-01), promo-tarefas, Task Gifts V2
- **Depende de:** 147 (RT-07-01), 150 (RT-07-04), 152 (RT-07-06)
- **Pronto quando:** Teste de banco: aplicar o modelo do quadrante 1 cria N tarefas acao_pdi com prazos 30/45/60...; reaplicar não cria nenhuma; applyTemplate e generatePDIFromNineBox não gravam mais em development_plan_actions.
- **Itens do inventário:** NOVO-01

### 10. Decidir com o dono os pontos de coexecutores e da troca de responsável  `RT-00-10`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Define em linguagem simples: numa tarefa feita a três, cada um ganha o valor cheio, uma parte, ou só o responsável? E se o chefe passa uma tarefa atrasada para outra pessoa, o atraso de antes fica com quem estava. Sem essa resposta, o consumidor paga de um jeito que alguém vai achar injusto.

- **De (Task Gifts):** nenhuma (task_scores tinha um único user_id: supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81)
- **Para:** doc do ecossistema (regra de pontos) e contrato do evento
- **Como:** Levar ao dono três opções com exemplo em pontos (só responsável; cheio para todos; dividido) e a regra de atraso por período de quem era responsável, com prazo de carência para quem recebe tarefa já vencida.
- **Regra de negócio:** Proposta: só o responsável pontua; o débito de atraso fica com quem era responsável em cada dia; quem recebe tarefa vencida tem 1 dia útil de carência.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 57 (RT-03-01), 179 (RT-08-17)
- **Pronto quando:** Decisão registrada no documento do ecossistema com os três exemplos e a opção escolhida.
- **Itens do inventário:** NOVO-12

### 11. Registrar que não há tarefa a migrar e quais 3 jobs tocam ações ou contagem de tarefa  `RT-00-11`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Deixa certo para o dono: não há tarefa a migrar (0 linhas). Há, porém, três jobs que precisam mudar junto (postmortem, relatório mensal, ranking) e um que precisa sair com a limpeza de webhooks.

- **De (Task Gifts):** supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:84-182 (15 jobs; check-overdue-postmortems :95-99, cleanup-idempotency-keys :111-112, exec-monthly-report-generation :153-154, refresh-leaderboard-cache :155-162) e :186-205 (nomes antigos desligados); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:319-326 (semente de penalty_rules só na migration); docs/prod-readiness.md:126
- **Para:** doc do ecossistema e docs/estado do Task Gifts
- **Como:** Reescrever o texto da RT-00-11 com a tabela job→etapa que o trata: RT-07-12, RT-07-19, RT-10-15 e RT-01-23.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** Documento publicado com os 15 jobs e a etapa responsável por cada um dos 4 afetados.
- **Itens do inventário:** NOVO-21

### 12. Anotar os documentos do Task Gifts que descrevem código de tarefa morto  `RT-00-12`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

Vários documentos do Task Gifts ainda falam do Bitrix órfão, de task_scores, das RPCs complete_task_score/apply_task_penalty/process_external_task sem chamador e das edges removidas na PR #54. O INVENTARIO_FUNCIONALIDADES ainda apresenta tudo isso como pronto. Quando o código sair, esses textos precisam mudar junto, senão alguém tenta 'recuperar' o que foi descartado. Fica registrado também que essas edges nunca creditaram ponto (add_user_xp não existe), então não há integração de tarefa ativa para desligar.

- **De (Task Gifts):** docs/agentes/regras-dominio.md:12-21; docs/estado/06-integracoes.md:205-210; docs/estado/05-edge-functions.md:44-46,56; ESTADO_ATUAL.md:5-12; INVENTARIO_FUNCIONALIDADES.md:184-194, 692-697, 950-963; docs/estado/03-hooks-services-lib.md:444-457; docs/estado/02-componentes.md:309-311 (PenaltyRulesManager e PositionsManager marcados como ✅); GAMIFICATION_AUDIT_REPORT.md:7-31
- **Para:** lista de pendências de documentação do bloco RT-01 (apoio à limpeza RB-207) e da etapa 164 (C-01)
- **Como:** Montar uma lista com documento, linhas, o que diz e quando atualizar ('quando o RT-01 apagar o código' ou 'quando a etapa 164 ligar o recebedor'). O INVENTARIO e o GAMIFICATION_AUDIT_REPORT ficam marcados como 'não usar como fonte de regra'.
- **Regra de negócio:** A entrada de tarefa no Task Gifts é só o evento do promo-tarefas (edge/tarefas-inbox e o recebedor do kit). Nada do Bitrix nem da antiga API externa é reconstruído.
- **Sistemas beneficiados:** Task Gifts V2, doc do ecossistema
- **Pronto quando:** A lista existe com os 8 documentos e as linhas, e cada um tem o gatilho de atualização ligado ao RT-01 ou à etapa 164.
- **Itens do inventário:** I84, I168, I321, I322, I323, I325

### 13. Fixar 'missão' para o jogo e 'tarefa' para o trabalho, e anotar a ajuda errada  `RT-00-13`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

No Task Gifts, 'missão' é o desafio do jogo e o termo 'quest' só sobrevive no código. A ajuda da tela, porém, diz 'Quests são tarefas diárias', o que mistura jogo com o trabalho que vem do promo-tarefas. O glossário passa a separar as duas palavras, e o extrato de pontos usa 'tarefa' para o que veio do sistema dono e 'missão' para o jogo.

- **De (Task Gifts):** docs/agentes/regras-dominio.md:91 (vocabulário 'missão'); src/components/HelpTooltip.tsx:55 ('Quests são tarefas diárias')
- **Para:** promo-ecossistema-docs/_fonte/capitulos/10-DECISOES-E-GLOSSARIO.md (seção GLOSSÁRIO, linha 290); regenerar o manual; vocabulário do extrato de pontos (bloco RT-04)
- **Como:** Pôr no glossário duas entradas: 'tarefa' (promo-tarefas, sistema dono) e 'missão' (jogo do Task Gifts, pode exigir N tarefas, etapa 172). Anotar como item do RT-11 a troca do texto de HelpTooltip.tsx:55 (mostrado em StatsGrid.tsx:339) para 'Missões são desafios que você completa para ganhar recompensas'.
- **Regra de negócio:** Na tela nunca se diz 'quest'. Missão é jogo, tarefa é trabalho, e uma missão pode contar tarefas, mas nunca é uma tarefa.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, doc do ecossistema
- **Depende de:** 1 (RT-00-01)
- **Pronto quando:** O glossário tem as duas entradas, e a troca do texto da ajuda está registrada como item do RT-11 com arquivo e linha.
- **Itens do inventário:** I324

### 14. Registrar que o design system e o padrão de 3 camadas do Task Gifts são só referência  `RT-00-14`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Nada do visual nem da arquitetura do Task Gifts precisa ser copiado para o promo-tarefas. O módulo usa as mesmas classes do shadcn e herda as cores e o foco visível do sistema onde roda. A redução de movimento e o contraste AA ele já resolve sozinho: useReducedMotion nas telas, src/lib/motion.ts e o teste movimentoEContraste. O desenho serviço → hook → componente também já existe, pelo adaptador. Os tokens de XP e moedas só servem para o extrato de pontos dentro do Task Gifts.

- **De (Task Gifts):** DESIGN_SYSTEM_REPORT.md:90-172 e 348-359; PADROES_LAYOUT_UX.md:97-343 (cores e tokens xp/coins/streak), :967-1002 e :1141-1156 (foco e redução de movimento), :1422-1511 (serviço, hook React Query, componente)
- **Para:** promo-tarefas/README.md (seção do contrato do hospedeiro, linha 50) e nota no capítulo do Task Gifts do manual
- **Como:** Acrescentar ao 'Contrato do hospedeiro' do README do promo-tarefas (linha 50) uma frase: cores e foco vêm do CSS de tokens do hospedeiro, e a redução de movimento e o contraste AA são do próprio módulo (src/lib/motion.ts; teste movimentoEContraste.test.tsx). Anotar na ficha do Task Gifts (_fonte/capitulos/A-CATALOGO-DE-SISTEMAS.md) que os tokens xp/coins ficam só no extrato (RT-04) e que o padrão de 3 camadas já existe em src/adapter.ts e src/hooks/tasks/useMyWorkItems.ts.
- **Regra de negócio:** O promo-tarefas não traz tema de cores próprio: cada sistema renderiza o módulo com as próprias cores e o próprio foco. Respeitar quem pede menos movimento e manter o contraste AA é obrigação do módulo, testada nele.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2, doc do ecossistema
- **Pronto quando:** O README do promo-tarefas tem a frase sobre tema, foco e movimento herdados do hospedeiro, e o manual registra que o design system e o padrão de 3 camadas do Task Gifts não são portados.
- **Itens do inventário:** I231, I233, I234


---

## Bloco RT-01 — Limpeza dos restos mortos de tarefa (Bitrix, API externa, webhooks de tarefa) e extração das ideias úteis (RB-207)

_Efeito no negócio: some do Task Gifts toda porta de entrada de tarefa que contraria a DD-88 e que ninguém usa, sem perder as ideias boas. Antes de apagar, copiar para o promo-tarefas como referência do adaptador temporário Bitrix/n8n (complementa as etapas 178, 183 e 185 do plano de 200): HMAC com janela contra repetição e idempotência por conteúdo, de-para Bitrix como chave_idempotencia 'bitrix:<id>', esquema do webhook do Bitrix, lote de eventos task.* da external-webhook e o desenho da external-api (etapa 38). Depois, descartar com motivo: process_external_task, complete_external_task, external_api_keys e suas funções, api_request_logs, webhook_idempotency, bitrix24_sync_mappings/tokens/webhook_logs, edges removidas do Bitrix, tela e job semanal de 'Chaves de API', colunas e serviços bitrix_task_id/createBitrixTaskScore, e os eventos de saída task.completed/task.overdue/quest.completed que ninguém emite (o promo-tarefas já publica tarefa.concluida/atrasada; o Task Gifts não reemite). Ajustar o teste de criação de webhook quando a lista mudar. task_scores e penalidades ficam para o RT-13._

### 15. Conferir em produção que tudo o que vai sair está vazio e sem uso  `RT-01-01`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de apagar qualquer coisa, prova com números que ninguém usa nada disso. Se aparecer uma linha sequer, a limpeza para e o caso vai ao dono, para não sumir com dado de alguém.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:2-16,19-31,34-49,66-90; supabase/migrations/20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:1-39; supabase/migrations/20260520163657_25dfdf55-387e-4b6a-87a8-b1fb2491ce04.sql:1-24; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:54,77; supabase/migrations/20260728210216_01d79f58-57ea-48d9-a859-ef3ddf891190.sql:183-190
- **Para:** Task Gifts V2 (relatório anexado ao PR da limpeza RB-207)
- **Como:** Rodar uma consulta só de leitura: contagem de external_api_keys, external_tasks, api_request_logs, webhook_idempotency e bitrix24_tokens/sync_mappings/webhook_logs, de webhook_subscriptions cujo events contém task.completed, task.overdue ou quest.completed, e de task_scores com bitrix_task_id preenchido ou source='bitrix24'. Além das linhas, procurar leitores dentro do próprio banco: select proname from pg_proc where prosrc ~ 'external_api_keys|external_tasks|api_request_logs|webhook_idempotency|bitrix24_' e select jobname, command from cron.job (o pg_depend não enxerga tabela citada dentro do corpo de função plpgsql). Já se sabe pelo repositório que há leitores vivos: api_request_logs é lida por get_error_budget_30d, get_reliability_slo, get_reliability_timeline e get_burn_rate (telas ErrorBudget, BurnRate, ReliabilitySLO e crons error-budget-monitor/burn-rate-monitor); webhook_idempotency é limpa por cleanup_expired_idempotency_keys (job 'cleanup-idempotency-keys', a cada 2 h); bitrix24_webhook_logs é limpa por cleanup_old_security_logs (job 'cleanup-old-security-logs', diário). Conferir também o job 'api-key-rotation-overdue-weekly'.
- **Regra de negócio:** Só se apaga o que tem 0 linhas e nenhum leitor; se houver dado, decide o dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** Relatório anexado ao PR com, por tabela: contagem de linhas, funções do banco que a citam (pg_proc.prosrc) e jobs do cron que a usam; mais o estado do job semanal. Toda tabela com linha > 0 ou com leitor fora do canal removido vai como exceção ao dono ou ganha passo próprio antes do drop.
- **Itens do inventário:** I18, I20, I21, I46, I61, I70, I71, I268, I267

### 16. Recuperar no GitHub o código das edges removidas e congelar os trechos úteis  `RT-01-02`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Guarda num lugar fixo os pedaços de código antigo que ainda ensinam algo, antes que o histórico se perca. Serve de exemplo real para a migração única das tarefas abertas do Bitrix (etapa 185 do plano de 200) e para a API de tarefas (etapa 38), sem depender de alguém lembrar como era.

- **De (Task Gifts):** supabase/functions/bitrix24-webhook/index.ts@e1b0f368d~1:74-126,186-195,299-359; supabase/functions/bitrix24-api/index.ts@e1b0f368d~1:111-135,229-262; supabase/functions/bitrix24-oauth/index.ts@e1b0f368d~1:20-180; supabase/functions/external-api/index.ts@e1b0f368d~1:26-461; supabase/functions/external-webhook/index.ts@e1b0f368d~1:60-825; supabase/functions/_shared/validation.ts@e1b0f368d~1:56-70
- **Para:** promo-tarefas docs/referencia/legado-task-gifts/ (pasta nova, só referência, fora do vendor-sync)
- **Como:** O clone local do Task Gifts é raso (55 commits) e o commit e1b0f368d não está nele, então os arquivos vêm do GitHub, no commit pai de e1b0f368d (PR #54). Copiar só as faixas de linhas citadas, cada uma com cabeçalho: origem (arquivo@commit:linhas), 'NÃO EXECUTAR' e o motivo da remoção. bitrix24-api e bitrix24-oauth entram apenas como uma linha de 'descartado' (não se copia código).
- **Regra de negócio:** O código antigo é só exemplo de leitura; nada dele roda em produção.
- **Sistemas beneficiados:** promo-tarefas, sistemas donos que recebem tarefas do Bitrix/n8n na transição
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** A pasta existe no promo-tarefas com um arquivo por edge, cada trecho com origem e commit, e fica fora de manifesto/ e do vendor-sync (check-promo-tarefas sem mudança de hash).
- **Itens do inventário:** I69, I72, I73, I74, I75, I82

### 17. Registrar como referência o HMAC com janela e a idempotência do Task Gifts, e dizer o que não copiar  `RT-01-03`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Deixa escrito, lado a lado, como o Task Gifts conferia assinatura e evitava processar o mesmo evento duas vezes, e o que o promo-tarefas já faz melhor. Quem montar o adaptador Bitrix/n8n não reinventa nem copia peça mais fraca.

- **De (Task Gifts):** supabase/functions/_shared/webhookSecurity.ts:15,21,44-82,84-117,119-125,133-184,186-209; supabase/functions/webhook-dispatcher/index.ts:52-98,105-196,218-241; supabase/functions/_shared/contracts/webhook-dispatcher.ts:1-60,186-205
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'Segurança de entrada')
- **Como:** Tabela comparativa. verifySignedWebhook (janela de 5 min) corresponde a assinatura.ts:64-92,125-160, inclusive o modo 'transicao'. claimIdempotency/complete/release corresponde a tarefa_inbox com on conflict do nothing (promo_tarefas_modelo.sql:471-480,919-922). Registrar que a 'retomada de reserva travada' não faz falta, porque entrada e processamento ocorrem na mesma transação. Registrar também que o webhook-dispatcher (3 tentativas na mesma chamada) não é portado: eventos-despachante tem fila no banco, 7 tentativas e fila de falhas.
- **Regra de negócio:** A entrada de evento de tarefa é sempre assinada e processada uma vez só.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 16 (RT-01-02)
- **Pronto quando:** A seção existe com a tabela 'Task Gifts → promo-tarefas → falta/não falta' e cita arquivo:linhas dos dois lados; o despachante consta como 'não portar' com o motivo.
- **Itens do inventário:** I60, I58

### 18. Especificar a chave de idempotência tirada do conteúdo para origens que não mandam id  `RT-01-04`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Esta é a única ideia que falta no promo-tarefas. Quando o Bitrix ou o n8n reenviam a mesma entrega sem um id próprio, o adaptador precisa gerar sempre o mesmo evento_id, senão a mesma tarefa entra duas vezes.

- **De (Task Gifts):** supabase/functions/_shared/webhookSecurity.ts:119-125 (derivedIdempotencyKey: SHA-256 do corpo)
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'evento_id derivado'), a ser implementada pelo adaptador das etapas 183 e 185
- **Como:** Escrever a regra: evento_id = UUID v5 com um namespace fixo do promo-tarefas, calculado sobre 'origem|tipo|id_externo|carimbo do evento'. Tem de ser UUID porque tarefa_inbox.evento_id é uuid (sql/promo_tarefas_modelo.sql:472); SHA-256 cru não cabe. Quando não houver nenhum id externo, usar o corpo canônico (chaves ordenadas, sem espaços). Incluir 3 vetores de teste (mesma entrega duas vezes dá o mesmo id; campo extra irrelevante não muda o id; mudança real muda o id). O código fica no adaptador temporário, não no kit vendorizado, para não forçar troca de hash em todos os sistemas.
- **Regra de negócio:** A mesma entrega repetida pela origem nunca vira duas tarefas.
- **Sistemas beneficiados:** promo-tarefas, sistemas donos que recebem tarefas do Bitrix/n8n na transição
- **Depende de:** 17 (RT-01-03)
- **Pronto quando:** A seção traz a fórmula com o namespace UUID v5 fixado, o corpo canônico e 3 vetores de teste com o UUID esperado, recalculados por um script de conferência. Também diz quando usar: só para entrada sem id próprio (por exemplo n8n durante a transição). Tarefa vinda do Bitrix usa a chave do RT-01-05 (ID do Bitrix).
- **Itens do inventário:** I60

### 19. Registrar o de-para Bitrix como chave_idempotencia 'bitrix:<id>'  `RT-01-05`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Na migração e na convivência com o Bitrix, cada tarefa nossa precisa apontar para a tarefa do Bitrix de onde veio, para não duplicar nem perder nada. Não precisa de tabela de de-para: a própria tarefa guarda a chave.

- **De (Task Gifts):** supabase/migrations/20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:16-29 (bitrix24_sync_mappings, bitrix_entity_type 'task' na :21)
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'De-para Bitrix'); usado em sql/promo_tarefas_modelo.sql:395,406-407 (chave_idempotencia com índice único)
- **Como:** Definir chave_idempotencia = 'bitrix:task:<ID>', com o ID normalizado para texto sem zeros à esquerda (chega como número ou texto). Registrar que ref_tipo/ref_id (sql:382-383) são uuid e não servem para o ID numérico do Bitrix, e que a tabela bitrix24_sync_mappings tem 0 linhas: não há dado a trazer.
- **Regra de negócio:** Uma tarefa do Bitrix corresponde a no máximo uma tarefa no sistema dono.
- **Sistemas beneficiados:** promo-tarefas, sistemas donos (migração das 107 tarefas avulsas)
- **Depende de:** 18 (RT-01-04)
- **Pronto quando:** A seção define o formato e a normalização do ID com 2 exemplos (número 123 e texto '0123' dão a mesma chave), e a etapa 185 a referencia.
- **Itens do inventário:** I70, I21, I82

### 20. Registrar o formato do webhook de tarefas do Bitrix e a tradução para o tarefas-inbox  `RT-01-06`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Mostra como o Bitrix avisa que uma tarefa foi criada, mudou, foi apagada ou concluída, e em que evento do promo-tarefas cada aviso vira. Registra o erro antigo: o ponto não sai de uma chamada direta, sai do evento tarefa.concluida.

- **De (Task Gifts):** supabase/functions/bitrix24-webhook/index.ts@e1b0f368d~1:74-91,93-111,113-126,186-195,299-359; supabase/functions/_shared/validation.ts@e1b0f368d~1:56-70
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'Webhook do Bitrix')
- **Como:** Documentar: corpo form-urlencoded; ID em data[FIELDS][ID], número ou texto (Bitrix24WebhookSchema). Mapear ONTASKADD/UPDATE/DELETE/COMPLETE para criação, atualização, cancelamento e conclusão da tarefa espelho via tarefas-inbox (inbox.ts:19-47 e tarefas_processar_evento, sql:894-1022). Avisar que o Bitrix se identifica por application_token no corpo, não pelo cabeçalho x-bitrix24-signature (a confirmar no portal), e que add_user_xp (linha 339) nunca existiu, por isso o XP nunca foi pago.
- **Regra de negócio:** Pontos por tarefa só nascem de tarefa.concluida publicada pelo dono; nenhum adaptador credita ponto direto.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2
- **Depende de:** 19 (RT-01-05)
- **Pronto quando:** A seção tem a tabela evento Bitrix → ação no promo-tarefas, o exemplo de corpo e a pendência 'confirmar application_token'. Fica escrito que o plano de 200 não prevê sincronia ao vivo com o Bitrix: a etapa 185 é migração única no corte, e o webhook ONTASK* nunca foi ligado (plano, linha 73). Por isso o adaptador só é construído se o dono pedir convivência.
- **Itens do inventário:** I69, I82

### 21. Registrar o lote de eventos task.* da external-webhook como modelo de importação em lote  `RT-01-07`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A migração das tarefas abertas do Bitrix precisa entrar de uma vez e dizer, item por item, o que entrou e o que falhou. A external-webhook já fazia isso (batch.tasks/batch.complete). Ficam também registrados os dois defeitos que não podem voltar.

- **De (Task Gifts):** supabase/functions/external-webhook/index.ts@e1b0f368d~1:60-90,108-162,239-265,372-403,617-675,745-825
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'Lote'), insumo da etapa 185
- **Como:** Descrever o formato do lote: lista de itens, cada um com chave própria e resultado individual (criado, já existia, erro com motivo), tudo chamando tarefas_processar_evento item a item. Listar as proibições: a penalidade feita lendo o saldo, subtraindo e gravando em profiles (duas chamadas ao mesmo tempo perdem uma), e a lista de edição da linha 378, que deixava a origem mudar xp_reward/coin_reward.
- **Regra de negócio:** Quem manda a tarefa não decide quanto ela vale em pontos; débito de pontos só pela camada de pontos, de forma atômica.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2
- **Depende de:** 20 (RT-01-06)
- **Pronto quando:** A seção traz o formato de lote com exemplo de resposta por item e as duas proibições, com a linha de origem; a etapa 185 a referencia.
- **Itens do inventário:** I75

### 22. Registrar o desenho da external-api como insumo da tarefas-api e dos desfechos de retrabalho e rejeição  `RT-01-08`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A API antiga aceitava concluir uma tarefa como 'no prazo', 'atrasada', 'retrabalho' ou 'rejeitada'. Os dois últimos ainda não existem como desfecho no promo-tarefas e importam para pontos e penalidades.

- **De (Task Gifts):** supabase/functions/external-api/index.ts@e1b0f368d~1:79-116,296-302,326-461
- **Para:** promo-tarefas docs/referencia/adaptador-transicao.md (seção 'API'), insumo da etapa 38 do plano de 200, do RT-06 e do RT-04
- **Como:** Comparar as rotas antigas (POST/GET /tasks, PUT /tasks/{id}, POST /tasks/{id}/complete) com as ações de tarefas-api (api.ts:1-61, sql:1023-1168). Anotar que a única lacuna de desenho é o desfecho rework/rejected, que vai para o RT-06 (devolução para retrabalho) e para o RT-04 (faixas). Os valores antigos (50 XP, 25 moedas, -25 por atraso, -50 por retrabalho) entram só como referência de faixa, sem importar. A API respondia 401 em 100% das chamadas (0 chaves).
- **Regra de negócio:** Retrabalho e rejeição são desfechos registrados pelo dono da tarefa; o valor em pontos é da tabela de faixas da camada de pontos.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2
- **Depende de:** 21 (RT-01-07)
- **Pronto quando:** A seção mapeia cada rota antiga para a ação nova ou 'não existe', e o RT-06 e o RT-04 citam os desfechos rework/rejected e os valores de referência.
- **Itens do inventário:** I74

### 23. Tirar task.completed, task.overdue e quest.completed das telas de webhook  `RT-01-09`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Hoje o admin pode assinar 'tarefa concluída', 'tarefa atrasada' e 'missão concluída', mas nada no sistema dispara esses avisos: ele acha que a integração está ligada e nunca recebe nada. Pela DD-88, quem anuncia evento de tarefa é o promo-tarefas (tarefa.concluida, tarefa.atrasada); o Task Gifts não reemite.

- **De (Task Gifts):** src/pages/WebhookSubscriptionNew.tsx:18-27,182; src/components/webhooks/EditWebhookDialog.tsx:15-24
- **Para:** Task Gifts V2 src/pages/WebhookSubscriptionNew.tsx, src/components/webhooks/EditWebhookDialog.tsx (lista única, por exemplo em src/lib/webhookEventos.ts)
- **Como:** Juntar as duas listas COMMON_EVENTS, hoje duplicadas, numa constante só e tirar dela os três nomes. Trocar o exemplo 'Bitrix24 · Produção' (linha 182) por um nome neutro. Na edição de uma assinatura antiga que ainda tenha um desses eventos, mostrar o aviso 'evento descontinuado: assine o barramento do promo-tarefas'.
- **Regra de negócio:** O Task Gifts não publica evento de tarefa; quem quer saber de tarefa assina o promo-tarefas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** grep por 'task.completed|task.overdue|quest.completed' em src/pages e src/components dá zero; as duas telas usam a mesma constante.
- **Itens do inventário:** I46, I56, I220, I272

### 24. Ajustar o teste de criação de webhook para a lista nova  `RT-01-10`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O teste do formulário marca 'task.completed' e quebraria com a lista nova. Ele passa a marcar um evento que existe e ganha uma checagem de que os eventos de tarefa não aparecem mais.

- **De (Task Gifts):** src/test/webhookCriacaoReplace.test.tsx:34-39 (clica em 'task.completed' na linha 37); src/test/webhookNovaAssinaturaDescarte.test.tsx:61,84,91
- **Para:** Task Gifts V2 src/test/webhookCriacaoReplace.test.tsx
- **Como:** Trocar na linha 37 o evento clicado por 'user.level_up' e acrescentar um caso que confere queryByText('task.completed') e queryByText('task.overdue') nulos. Em webhookNovaAssinaturaDescarte.test.tsx, trocar o nome de exemplo 'Bitrix24' por um neutro (só texto, sem mudar o que o teste verifica).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 23 (RT-01-09)
- **Pronto quando:** vitest dos dois arquivos verde, e o novo caso falha se alguém recolocar task.completed na lista.
- **Itens do inventário:** I57, I351

### 25. Limpar os eventos de tarefa gravados em assinaturas de webhook  `RT-01-11`

**Tipo:** migrar_dado · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Garante que nenhuma assinatura guardada no banco continue esperando um evento de tarefa que nunca vai chegar. Hoje há 0 assinantes, então o efeito é preventivo.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:34-49 (webhook_subscriptions.events TEXT[])
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_webhook_sem_eventos_de_tarefa.sql
- **Como:** Migration idempotente: update webhook_subscriptions set events = array_remove(array_remove(array_remove(events,'task.completed'),'task.overdue'),'quest.completed') onde o array contém algum deles, registrando em audit_logs quantas linhas mudaram. Mais um CHECK que recusa esses três nomes em events, para não voltarem pela API.
- **Regra de negócio:** O Task Gifts não publica evento de tarefa.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 23 (RT-01-09)
- **Pronto quando:** Depois da migration, select count(*) from webhook_subscriptions where events && array['task.completed','task.overdue','quest.completed'] = 0, e um insert com 'task.completed' é recusado pelo CHECK.
- **Itens do inventário:** I46, I56

### 26. Remover a tela 'Chaves de API', o serviço e os testes dela  `RT-01-12`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A tela emite 'chaves de integração' que não abrem porta nenhuma: a external-api, única que as aceitava, foi removida. Sem a tela, o admin não entrega a um parceiro uma chave achando que ela funciona.

- **De (Task Gifts):** src/pages/ApiKeysAdmin.tsx:1-268; src/components/admin/CreateApiKeyDialog.tsx:1-159; src/components/admin/IssuedCredentialDialog.tsx:1-87; src/services/apiKeysService.ts:1-93; src/App.tsx:120,329; src/lib/routeChunks.ts:15; src/pages/AdminPanel.tsx:189; src/test/apiKeysService.test.ts:1-165; src/test/chaveApiPedeConfirmacao.test.tsx:1-84
- **Para:** Task Gifts V2 (arquivos apagados; rota e card do painel retirados)
- **Como:** Apagar os 4 arquivos de tela e serviço e os 2 testes. Tirar o lazy import (App.tsx:120), a rota /admin/api-keys (App.tsx:329), a entrada '/admin/api-keys' de src/lib/routeChunks.ts:15 e o card do AdminPanel.tsx:189. IssuedCredentialDialog só é usado por ApiKeysAdmin e pelo teste, então sai junto. Quem acessar /admin/api-keys cai na página de não encontrado.
- **Regra de negócio:** Tarefa de fora entra pelo promo-tarefas (tarefas-inbox/tarefas-api), com assinatura por sistema, nunca por chave emitida no Task Gifts.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** grep por 'ApiKeysAdmin|apiKeysService|CreateApiKeyDialog|IssuedCredentialDialog|/admin/api-keys' em src dá zero; tsc, vitest e build verdes.
- **Itens do inventário:** I80, I271

### 27. Desligar o job semanal de troca de chave e apagar a função dele  `RT-01-13`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Toda segunda-feira o banco gera alerta de segurança sobre chaves que não servem para nada. Desligar tira esse ruído da caixa de alertas.

- **De (Task Gifts):** supabase/migrations/20260728210216_01d79f58-57ea-48d9-a859-ef3ddf891190.sql:139-190; supabase/migrations/20261228210000_reaplica_mensagens_funcoes_divergentes.sql:23
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_rotacao_chave_api.sql
- **Como:** Migration: cron.unschedule('api-key-rotation-overdue-weekly') protegido por EXISTS, e depois drop function if exists public.check_api_key_rotation_overdue(). Alertas antigos desse tipo ficam como histórico, sem apagar.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 26 (RT-01-12)
- **Pronto quando:** select count(*) from cron.job where jobname='api-key-rotation-overdue-weekly' = 0, e a função não aparece em pg_proc.
- **Itens do inventário:** I80

### 28. Apagar as funções de chave de API  `RT-01-14`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Remove do banco as funções que validavam e administravam as chaves da antiga entrada de tarefas. Elas só serviam ao canal removido, e cada função a mais é superfície de ataque.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:909-936,1896-1928; supabase/migrations/20260728210216_01d79f58-57ea-48d9-a859-ef3ddf891190.sql:2,46,79,111; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:141-172
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_funcoes_chave_api.sql
- **Como:** Migration com drop function if exists de validate_api_key(text,text), create_external_api_key, rotate_external_api_secret(uuid), set_external_api_key_active(uuid,boolean), delete_external_api_key(uuid) e list_external_api_keys(), com as assinaturas exatas tiradas de pg_proc. Roda antes do drop das tabelas (RT-01-16).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 26 (RT-01-12), 27 (RT-01-13)
- **Pronto quando:** select proname from pg_proc where proname ~ '(validate_api_key|external_api_key|external_api_secret)' não retorna nada.
- **Itens do inventário:** I19, I79

### 29. Apagar process_external_task e complete_external_task  `RT-01-15`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Tira do banco as duas funções que ligavam tarefa de fora à pessoa pelo e-mail e pagavam pontos pelo que o remetente dizia, inclusive pagando de novo a mesma conclusão. O pagamento passa a vir só do consumidor de tarefa.concluida (RT-02/RT-03).

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:174-227,229-327; supabase/migrations/20260711192623_7a46baef-8f78-4c1d-a09f-c03ede842682.sql:26-27,50-51
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_tarefa_externa.sql
- **Como:** Migration com drop function if exists das duas, com as assinaturas exatas. Motivos registrados no comentário da migration: vínculo por e-mail (o ecossistema usa o colaborador do DP V3, sql:362/596), atraso calculado e ignorado (:261-264), status desconhecido paga cheio e não há trava contra crédito duplo.
- **Regra de negócio:** Pessoa é identificada pelo colaborador do DP V3, nunca pelo e-mail; uma conclusão gera no máximo um crédito.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** As duas funções não existem em pg_proc e o grep no repositório (fora de migrations antigas e docs) dá zero.
- **Itens do inventário:** I15, I16, I77, I269, I270

### 30. Apagar as tabelas external_tasks e external_api_keys (api_request_logs fica até as telas de confiabilidade deixarem de lê-la)  `RT-01-16`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Some do banco toda a antiga porta de entrada de tarefas por chave de API, que tinha falha de segurança e 0 linhas. O que entra de fora passa a ser só o evento assinado do promo-tarefas.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:2-16,19-31,66-90,129-131,137-139; supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:44,94,132,396,748,954-956
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_tabelas_api_externa.sql
- **Como:** Migration na ordem das dependências: external_tasks primeiro (FK para external_api_keys), depois external_api_keys com cascade, o que só derruba a FK api_request_logs.api_key_id. api_request_logs NÃO é apagada neste bloco: get_error_budget_30d (20261220000000:74,102), get_reliability_slo e get_reliability_timeline (20260712214816:42,107) e get_burn_rate (20260712223931:33) leem essa tabela. Elas alimentam as telas ErrorBudget, BurnRate e ReliabilitySLO e os crons error-budget-monitor e burn-rate-monitor. Apagar a tabela faria essas funções darem erro em produção. A remoção dela vai como decisão à parte, junto com reescrever essas 4 funções sem a parte de API. Antes do drop, conferir leitores com pg_proc.prosrc, porque o pg_depend não vê tabela citada em corpo plpgsql. Os gatilhos update_*_updated_at e as políticas caem junto.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 28 (RT-01-14), 29 (RT-01-15)
- **Pronto quando:** external_tasks e external_api_keys não existem em information_schema.tables. api_request_logs continua, sem a FK api_key_id. select public.get_error_budget_30d() e select public.get_burn_rate(60) rodam sem erro como service_role. O teste de RLS/grants do repositório continua verde.
- **Itens do inventário:** I18, I20, I268, I79

### 31. Apagar webhook_idempotency e a biblioteca webhookSecurity.ts sem uso  `RT-01-17`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Nenhum código lê ou grava essa tabela desde que as edges de entrada saíram, e a biblioteca não tem chamador. A ideia útil dela já foi guardada no promo-tarefas (RT-01-03 e RT-01-04).

- **De (Task Gifts):** supabase/migrations/20260520163657_25dfdf55-387e-4b6a-87a8-b1fb2491ce04.sql:1-24; supabase/migrations/20260728204549_157d9c62-d7e3-462a-b546-bd93b8a2e0a0.sql:1-7; supabase/functions/_shared/webhookSecurity.ts:1-209
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_webhook_idempotency.sql; arquivo _shared apagado
- **Como:** Confirmar com grep que nenhum arquivo de supabase/functions importa webhookSecurity (hoje: zero) e apagar o arquivo. Na migration, nesta ordem: cron.unschedule('cleanup-idempotency-keys') protegido por EXISTS (agendado a cada 2 h em 20261228120000:111-112); drop function if exists public.cleanup_expired_idempotency_keys() (20260520163657:25-30, a única que ainda apaga nessa tabela); por fim drop table if exists public.webhook_idempotency.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 17 (RT-01-03), 18 (RT-01-04)
- **Pronto quando:** A tabela e a função cleanup_expired_idempotency_keys não existem; select count(*) from cron.job where command ilike '%idempotency%' = 0; o arquivo foi removido e o deno check das edges restantes passa.
- **Itens do inventário:** I60, I61

### 32. Apagar as tabelas bitrix24_tokens, bitrix24_sync_mappings e bitrix24_webhook_logs  `RT-01-18`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O Bitrix sai do ecossistema e essas tabelas estão vazias desde a remoção das edges (PR #54). Sai também o lugar onde um token OAuth do Bitrix poderia ficar guardado.

- **De (Task Gifts):** supabase/migrations/20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:1-13,16-29,30-39; supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:32,51,80,115,161
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_remove_tabelas_bitrix.sql
- **Como:** Migration em dois passos. 1) Recriar public.cleanup_old_security_logs (versão em vigor: 20261228170000:160-214) sem o bloco 'DELETE FROM public.bitrix24_webhook_logs' e sem a chave bitrix24_webhook_logs_deleted no retorno, mantendo o resto igual (rate_limit_logs, login_attempts, session_logs, blocked_ips) e os mesmos grants. 2) Depois de conferir a contagem 0 (RT-01-01) e de o de-para estar documentado como chave_idempotencia (RT-01-05), drop table if exists das três tabelas bitrix24_*.
- **Regra de negócio:** A referência cruzada com o Bitrix, enquanto existir, fica na chave_idempotencia da tarefa no sistema dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 19 (RT-01-05)
- **Pronto quando:** Nenhuma tabela bitrix24_% existe no schema public, e select public.cleanup_old_security_logs(30) roda sem erro e devolve as contagens das outras tabelas.
- **Itens do inventário:** I21, I70, I71, I72, I73

### 33. Remover createBitrixTaskScore, getBitrixTaskScore e o campo bitrix_task_id do serviço de pontuação  `RT-01-19`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Apaga o código do navegador que gravaria pontuação de tarefa do Bitrix direto na ficha de pontos, sem chamador e contra a DD-88. Fecha a pendência que a própria doc deixou em aberto ('manter ou remover').

- **De (Task Gifts):** src/services/positionsService.ts:60,75,310,460-497
- **Para:** Task Gifts V2 src/services/positionsService.ts
- **Como:** Apagar o bloco '=== BITRIX24 INTEGRATION ===' (460-497), tirar bitrix_task_id do createTaskScore (310) e bitrix_task_id/bitrix_metadata do tipo TaskScore (60, 75). O resto do task_scores fica intacto: a tabela e as penalidades ficam para o RT-13.
- **Regra de negócio:** Pontuação de tarefa não é gravada pelo navegador; nasce do evento tarefa.concluida.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 15 (RT-01-01)
- **Pronto quando:** grep -i 'bitrix' em src/services dá zero; tsc e vitest verdes.
- **Itens do inventário:** I81, I104, I189, I267

### 34. Apagar as colunas bitrix_task_id e bitrix_metadata de task_scores e regerar os tipos  `RT-01-20`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Tira da ficha de pontos as colunas do Bitrix. A ligação certa com a tarefa de origem (sistema dono + id da tarefa no dono) é criada no RT-02 (etapa 164 C-01), sem herdar coluna morta.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:49-58,76-77
- **Para:** Task Gifts V2 supabase/migrations/<data>_rb207_task_scores_sem_bitrix.sql; src/integrations/supabase/types.ts
- **Como:** Migration: conferir 0 linhas com bitrix_task_id não nulo ou source='bitrix24' (RT-01-01), depois alter table task_scores drop column if exists bitrix_task_id, drop column if exists bitrix_metadata. Atualizar o comentário do default de source (sem 'bitrix24') e regerar types.ts.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 33 (RT-01-19)
- **Pronto quando:** As colunas não existem em information_schema.columns, types.ts não tem 'bitrix_' e tsc passa.
- **Itens do inventário:** I81, I267

### 35. Atualizar a documentação do Task Gifts e do ecossistema com o que saiu, o motivo e o substituto  `RT-01-21`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quem abrir a documentação depois não tenta 'recuperar' a integração antiga nem procura tela que não existe. Fica uma tabela única do que saiu, por que saiu e o que faz o papel agora.

- **De (Task Gifts):** docs/estado/06-integracoes.md:205-209; docs/agentes/regras-dominio.md:12-21; docs/estado/01-paginas-e-rotas.md, 03-hooks-services-lib.md, 05-edge-functions.md, 08-migrations.md, 09-validacao-e-errata.md; docs/agentes/vercel-deploy.md; INVENTARIO_FUNCIONALIDADES.md; src/lib/runbooks.ts:83; src/pages/SecurityRunbook.tsx:48
- **Para:** Task Gifts V2 docs/estado/*, docs/agentes/regras-dominio.md, .env.example; doc do ecossistema (registro RB-207 / DD-88)
- **Como:** Tabela item → motivo → substituto no promo-tarefas (tarefas-inbox, tarefas-api, eventos-despachante, contratos tarefa.*), marcando RB-207 como concluída. Trocar o 'manter até integração Bitrix real' de 06-integracoes.md:208 por 'removido (RT-01)'. Corrigir as frases desatualizadas: VITE_BITRIX_WEBHOOK_URL 'em .env.example:11' (já não existe; também em 03-hooks-services-lib.md e vercel-deploy.md) e o link /bitrix24 no MobileDrawer (regras-dominio.md). Tirar 'Bitrix24' dos exemplos de destinatário em src/lib/runbooks.ts:83 e src/pages/SecurityRunbook.tsx:48. Registrar que api_request_logs ficou por causa das funções de confiabilidade (RT-01-16) e apontar para a pasta de referência do promo-tarefas (RT-01-02 a RT-01-08). Os tipos Bitrix de ponto eletrônico em src/types/charts.ts ficam fora deste bloco, por não serem de tarefa.
- **Regra de negócio:** DD-88: o Task Gifts não é sistema de tarefas; só dá ou tira pontos lendo tarefa.concluida/cancelada.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 25 (RT-01-11), 30 (RT-01-16), 31 (RT-01-17), 32 (RT-01-18), 34 (RT-01-20)
- **Pronto quando:** grep por 'external_api_keys|process_external_task|createBitrixTaskScore|/admin/api-keys|VITE_BITRIX' em docs/ só aparece dentro da tabela de removidos; grep -i bitrix em src/lib/runbooks.ts e src/pages/SecurityRunbook.tsx dá zero.
- **Itens do inventário:** I18, I19, I20, I21, I46, I56, I61, I71, I80, I81, I104, I189, I267, I268, I271, I272

### 36. Verificar a limpeza de ponta a ponta no código, no banco e nas referências do plano  `RT-01-22`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Prova que nenhuma porta de entrada de tarefa contrária à DD-88 sobrou no Task Gifts e que as ideias boas estão guardadas no promo-tarefas e ligadas às etapas que vão usá-las.

- **De (Task Gifts):** repositório inteiro (src/, supabase/functions/, supabase/migrations/ novas do RT-01)
- **Para:** Task Gifts V2 (checklist no PR) + promo-tarefas docs/referencia/
- **Como:** Rodar: grep sem resultado para task.completed, task.overdue, quest.completed, ApiKeysAdmin, apiKeysService, bitrix_task_id, createBitrixTaskScore, webhookSecurity, external_api_keys e process_external_task (fora de migrations antigas e da tabela de removidos); tsc, vitest, build e check de migrations verdes; consulta no banco confirmando que tabelas, funções, colunas e jobs removidos não existem; painel admin sem o card 'Chaves de API'. Confirmar que nada vivo quebrou: cleanup_old_security_logs(30), get_error_budget_30d() e get_burn_rate(60) rodam sem erro, e nenhum job em cron.job cita objeto apagado. Conferir que as etapas 38 e 185 do plano de 200 e os blocos RT-02, RT-04 e RT-06 citam a pasta de referência.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 24 (RT-01-10), 35 (RT-01-21)
- **Pronto quando:** Checklist do PR todo marcado, com a saída dos greps (zero linhas), das consultas ao banco (zero linhas) e dos testes verdes anexada.
- **Itens do inventário:** I15, I16, I18, I19, I20, I21, I46, I56, I57, I58, I60, I61, I69, I70, I71, I72, I73, I74, I75, I77, I79, I80, I81, I82, I104, I189, I220, I267, I268, I269, I270, I271, I272, I351


---

## Bloco RT-02 — Contrato do fato de tarefa e caixa de entrada de pontos no Task Gifts (complementa C-01, etapa 164)

_Efeito no negócio: cada tarefa concluída, cancelada, reaberta ou atrasada em qualquer sistema chega ao Task Gifts uma única vez e com dados confiáveis. Definir o espelho local do fato (não é tarefa) a partir do que task_scores e external_tasks tinham de útil, identificado por sistema_dono + tarefa_dono_id e pessoa por dp_colaborador_id; trocar o enum próprio de situação pela lista do promo-tarefas; levar para o contrato (promo-tarefas contratos/) os campos que o Task Gifts precisa (atraso_horas_uteis, origem própria/regra/atribuída, criador, motivo de devolução). Fazer do extrato economy_grants com economy_credit/economy_reward_source a base: novo kind 'task' com source_id = evento_id, ramo 'task' lendo o espelho local sem auth.uid(), débito e estorno sem valor negativo. Registrar as lições antifraude: crédito, dano e avanço de missão por tarefa só no servidor, a partir do evento, nunca do navegador; gestor concluir duas vezes não pode creditar duas vezes; origem 'task' de carta/raspadinha só pela caixa de entrada._

### 37. Fechar o desenho do fato de tarefa no Task Gifts  `RT-02-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Registra por escrito, antes de qualquer código, que o Task Gifts guarda só o 'fato recebido' (uma tarefa foi concluída, cancelada, reaberta ou ficou atrasada), nunca a tarefa. Define quatro pontos: o fato é identificado por sistema_dono + tarefa_dono_id; a pessoa, por dp_colaborador_id; o extrato é a base dos pontos; e o lançamento nunca tem valor negativo. Assim ninguém recria um segundo cadastro de tarefa no Task Gifts.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81 (task_scores); supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:67-90 (external_tasks, UNIQUE em :89); supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-51 (economy_grants)
- **Para:** doc do ecossistema (promo-ecossistema-docs ECOSSISTEMA/sistemas/Task_Gifts_V2.md, seção 'Fato de tarefa') + docs/decisoes/ do Task Gifts
- **Como:** Escrever uma decisão curta com: o espelho é a tabela tarefa_fatos (sem colunas de ponto nem de Bitrix), o kind 'task' com source_id = evento_id, e os kinds 'task_estorno' e 'task_atraso' com amount >= 0 mais a coluna de sentido. Aproveitar de external_tasks só a ideia da chave única (sistema + id). De task_scores, aproveitar só o formato do veredito (atrasou? quanto?).
- **Regra de negócio:** Task Gifts não é sistema de tarefas (DD-88). Só dá ou tira pontos lendo os eventos tarefa.*, e cada evento conta uma única vez.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** bloco RT-00
- **Pronto quando:** A decisão está publicada no Task_Gifts_V2.md com os 4 pontos (chave do fato, chave da pessoa, kind e source_id, sem negativo) e foi citada pela etapa 164 (C-01). Nenhuma etapa seguinte cria coluna de ponto dentro do espelho.
- **Itens do inventário:** I6, I17, I76, I242, I362

### 38. Descartar a lista de situações própria do Task Gifts  `RT-02-02`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A lista do Task Gifts (pendente, no prazo, atrasada, rejeitada, retrabalho) mistura etapa de trabalho com veredito de pontos. Ela também não tem 'concluída', e isso já quebrou o bingo e a guerra. Ela deixa de receber qualquer uso novo e sai de cena quando os leitores antigos forem migrados.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:3; src/integrations/supabase/types.ts:13245-13250; src/lib/cardPackTriggers.ts:69; src/lib/bossAutoHooks.ts:122
- **Para:** nenhum (vale a lista do promo-tarefas, sql/promo_tarefas_modelo.sql:368-369); de-para registrado em docs/decisoes/ do Task Gifts
- **Como:** Registrar o de-para: on_time/late viram tarefa.concluida com atraso_horas_uteis; rework vira tarefa.reaberta; rejected fica sem par até existir aprovação (A-26/RT-06); pending não gera evento. Pôr no ci.yml um teste de busca com lista fechada dos 7 arquivos que hoje citam task_completion_status (src/integrations/supabase/types.ts e as migrations 20251223002456, 20260522143342, 20260728123140, 20260728183016, 20261228120000, 20261228170000). O mesmo teste também vigia as cópias à mão dos valores ('on_time', 'late', 'rework', 'rejected') em src/lib/cardPackTriggers.ts, src/lib/bossAutoHooks.ts, src/services/positionsService.ts, src/services/highPotentialService.ts e src/hooks/usePositions.ts, porque elas não usam o nome do tipo. O DROP TYPE fica para RT-13, depois de RT-10.
- **Regra de negócio:** Situação da tarefa só existe no sistema dono (backlog, todo, doing, waiting, done, cancelled). Atraso é medida, não situação.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 37 (RT-02-01)
- **Pronto quando:** O de-para está publicado. O teste de busca roda no ci.yml e falha quando se adiciona task_completion_status num arquivo fora da lista de 7, ou um novo uso de 'on_time'/'late'/'rework'/'rejected' em src/ fora dos 5 arquivos atuais. O ticket do DROP TYPE está ligado a RT-13.
- **Itens do inventário:** I1, I243

### 39. Mapear cada campo da tarefa pontuada para o campo do evento  `RT-02-03`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Mostra, campo por campo, o que de task_scores/TaskScore sobrevive e de onde passa a vir. Com isso nenhum desenvolvedor recalcula atraso ou inventa campo no Task Gifts. Os campos do Bitrix morrem.

- **De (Task Gifts):** src/services/positionsService.ts:56-78 (TaskScore); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81
- **Para:** docs/decisoes/ do Task Gifts (tabela de-para do fato de tarefa)
- **Como:** Montar a tabela: late_hours vira atraso_horas_uteis (vem pronto do dono, em horas úteis); is_late vira atraso_horas_uteis > 0; rework_count vira a contagem de tarefa.reaberta; deadline_at vira prazo; completed_at vira concluida_em; title vira titulo; source vira sistema_dono; user_id vira dp_colaborador_id mais o vínculo. xp_earned/coins_earned/xp_penalty saem do espelho e vão para economy_grants. bitrix_task_id e bitrix_metadata são descartados, e o tipo TaskScore é apagado depois (RT-13).
- **Regra de negócio:** O atraso é medido pelo dono na régua de horas úteis e o consumidor nunca recalcula.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 37 (RT-02-01)
- **Pronto quando:** A tabela de-para cobre os 21 campos de TaskScore, cada um com destino ou 'descartado' e o motivo, e foi revisada contra contratos/eventos/tarefa.concluida/v2.json.
- **Itens do inventário:** I93, I182, I242

### 40. Conferir que o contrato já traz atraso, origem e versão  `RT-02-04`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** feito

Confirma que três campos já estão no contrato 0.15.1: atraso em horas úteis, origem (própria, regra, atribuída) e versao_dono. Isso vale para os quatro eventos que o Task Gifts assina. A parte de prazo e origem não precisa de trabalho novo.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:72-74 (is_late, late_hours, rework_count)
- **Para:** promo-tarefas contratos/eventos/tarefa.concluida/v2.json, tarefa.cancelada/v2.json, tarefa.reaberta/v1.json, tarefa.atrasada/v1.json; sql/promo_tarefas_modelo.sql:550-561, 589-627, 758-782
- **Como:** Prova no código: o campo origem está em tarefa.concluida/v2.json:61-69 e atraso_horas_uteis em :85-89. O motor calcula a origem em promo_tarefas_modelo.sql:550-561 e publica em :594, 625 e 782. A chave_negocio tarefa:{id}:v{versao} está em contratos/registro.json:341-425. Basta rodar edge/testes/cruzada-versoes.ts e ponte.test.ts.
- **Regra de negócio:** Tarefa 'própria' não dá ponto nem penalidade. Quando a origem está ausente (produtor antigo), conta como própria.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas (todos os sistemas donos)
- **Pronto quando:** Os testes ponte e cruzada-versoes do promo-tarefas 0.15.1 passam. Os quatro schemas têm origem, versao_dono e (concluida/cancelada/atrasada) atraso_horas_uteis.
- **Itens do inventário:** I6, I182

### 41. Levar o criador da tarefa para os eventos de fechamento e atraso  `RT-02-05`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Os eventos passam a dizer quem criou a tarefa (criado_por_colaborador_id), e não só a origem. O Task Gifts precisa disso para dois usos: pegar pares que criam tarefas um para o outro só para ganhar pontos (C-07) e mandar a contestação para o RH quando foi o chefe quem criou a tarefa (C-12).

- **De (Task Gifts):** nenhuma (task_scores e external_tasks não guardavam criador: 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81)
- **Para:** promo-tarefas contratos/eventos/tarefa.concluida/v2.json, tarefa.cancelada/v2.json, tarefa.reaberta/v1.json, tarefa.atrasada/v1.json, contratos/compat.lock.json; sql/promo_tarefas_modelo.sql:588-596 e 770-783
- **Como:** Adicionar dois campos opcionais em dados: criado_por_colaborador_id (uuid, de tarefas.criado_por_id) e criada_em (timestamptz, de tarefas.created_at). dados já aceita campos a mais (additionalProperties true). O motor preenche os dois em v_base de tarefas_publicar_ponte (promo_tarefas_modelo.sql:588-596) e no payload da varredura de atraso (:770-783). Atualizar compat.lock.json só com as adições e lançar o promo-tarefas 0.16.0.
- **Regra de negócio:** O criador é informado pelo dono no momento do evento. Ausente quer dizer criada por regra.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** 40 (RT-02-04)
- **Pronto quando:** Concluir uma tarefa atribuída publica tarefa.concluida com criado_por_colaborador_id igual ao criador e criada_em igual a tarefas.created_at. Uma tarefa de regra sai sem criado_por_colaborador_id. O compat.lock só cresce, e os testes cruzada-versoes e ponte passam.
- **Itens do inventário:** I93, I182

### 42. Levar o motivo da devolução para o evento de reabertura  `RT-02-06`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quando a tarefa volta para retrabalho, o evento passa a trazer o motivo. Assim o extrato mostra 'devolvida: faltou anexo' em vez de só 'estorno', e o retrabalho conta pelas reaberturas, sem campo de contagem.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:248-251 e 307-317 (status 'rework' só incrementa rework_count, sem motivo); 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:74
- **Para:** promo-tarefas contratos/eventos/tarefa.reaberta/v1.json (campo opcional motivo_reabertura); sql/promo_tarefas_modelo.sql:598-606
- **Como:** Adicionar motivo_reabertura (texto, opcional) em dados de tarefa.reaberta v1, sem mudar a versão. O motor preenche esse campo a partir da coluna de motivo da devolução criada em RT-06. Enquanto RT-06 não existir, o campo sai ausente.
- **Regra de negócio:** Retrabalho é contado pelo número de eventos tarefa.reaberta da tarefa. 'Recusada' só ganha par quando houver aprovação (A-26).
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** 41 (RT-02-05), bloco RT-06
- **Pronto quando:** Devolver uma tarefa com motivo publica tarefa.reaberta com motivo_reabertura. Reabrir sem motivo publica sem o campo. O compat.lock só cresce.
- **Itens do inventário:** I93, I182

### 43. Ligar o perfil do Task Gifts ao colaborador do DP  `RT-02-07`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cada pessoa do Task Gifts passa a ser achada pelo dp_colaborador_id que vem no evento, e não pelo e-mail, que muda e se repete. O evento de alguém ainda não ligado fica em espera até o RH ligar, e ninguém perde ponto por isso.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:72-73 (user_email como chave da pessoa, descartado)
- **Para:** Task Gifts camada de pontos: nova migration supabase/migrations/<data>_vinculo_dp_colaborador.sql (profiles.dp_colaborador_id único)
- **Como:** Adicionar profiles.dp_colaborador_id (uuid, único, opcional). Criar a função tarefa_resolver_pessoa(dp_colaborador_id) só para service_role. Criar também a visão 'fatos sem dono' que alimenta a regra 2 da etapa 164. Quando o vínculo é gravado, os fatos parados daquela pessoa são reprocessados.
- **Regra de negócio:** A pessoa é identificada só pelo dp_colaborador_id. Fato sem vínculo não pontua até ser ligado e não se perde.
- **Sistemas beneficiados:** Task Gifts V2, Departamento Pessoal V3
- **Depende de:** 37 (RT-02-01), 164 (C-01)
- **Pronto quando:** Um evento com dp_colaborador_id sem vínculo aparece em 'sem dono'. Gravar o vínculo reprocessa o evento e lança o fato uma vez. Dois perfis com o mesmo dp_colaborador_id são recusados.
- **Itens do inventário:** I17, I76

### 44. Criar o espelho local do fato de tarefa  `RT-02-08`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cria a tabela tarefa_fatos: uma linha por evento recebido, com o que o Task Gifts precisa para pontuar e mostrar o extrato. Os campos são sistema, id da tarefa no dono, versão, pessoa, título, tipo, origem, criador, prazo, data, atraso em horas úteis, dias de atraso e motivo. Não tem ponto, não tem Bitrix e ninguém grava pelo navegador.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81 e 141-144 (task_scores com INSERT/UPDATE abertos); supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1279-1283; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:89 (UNIQUE sistema+id)
- **Para:** Task Gifts camada de pontos: nova migration supabase/migrations/<data>_tarefa_fatos.sql
- **Como:** Chave primária evento_id. Únicos (sistema_dono, tarefa_dono_id, versao_dono, tipo_evento) e, para atraso, (sistema_dono, tarefa_dono_id, dia). RLS com leitura da própria linha e do gestor; escrita só service_role. task_scores fica congelada sem escrita nova até a queda em RT-13: cair as três policies que ainda deixam gravar (20261228140000_congela_rls_e_grants_producao.sql:1279 'Admins can manage task scores' FOR ALL, :1281 INSERT e :1282 UPDATE) e revogar INSERT/UPDATE/DELETE de authenticated na tabela.
- **Regra de negócio:** O espelho é a memória do fato e não da tarefa. O mesmo fato nunca vira duas linhas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 39 (RT-02-03), 43 (RT-02-07)
- **Pronto quando:** A migration roda duas vezes sem erro. Um usuário autenticado não consegue INSERT/UPDATE em tarefa_fatos nem em task_scores. Uma segunda linha com a mesma chave é recusada.
- **Itens do inventário:** I6, I17, I76, I242

### 45. Fazer o consumidor gravar o espelho a partir da caixa de entrada  `RT-02-09`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cada evento tarefa.* aceito na caixa de entrada vira uma linha no espelho, uma única vez. Reenvio, evento repetido ou evento de um sistema falando de tarefa de outro sistema não geram nada novo.

- **De (Task Gifts):** nenhuma no Task Gifts (as portas de entrada foram apagadas); ideia de processamento em /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:920-1014 (tarefa_inbox processado_em/resultado)
- **Para:** Task Gifts camada de pontos: função tarefa_fato_processar(evento_id) em migration nova, chamada pelo recebedor do kit (promo_eventos_modelo.sql:118-128, eventos_receber :310-337) instalado na etapa 164
- **Como:** A função roda como service_role e lê evento_inbox. Ela confere que sistema_dono é igual à origem do envelope, resolve a pessoa (RT-02-07), insere em tarefa_fatos com ON CONFLICT DO NOTHING e marca evento_inbox.processado_em. evento_inbox não tem coluna de resultado (promo_eventos_modelo.sql:118-128) e o arquivo é vendorado com trava de hash. Por isso o resultado ('ok', 'duplicado', 'sem_dono', 'origem_divergente') vai para uma tabela local do Task Gifts (tarefa_fato_processamento, chave evento_id), criada nesta migration. O evento 'sem_dono' é reprocessado com eventos_reprocessar (promo_eventos_modelo.sql:367-376) quando o vínculo é gravado.
- **Regra de negócio:** Um sistema só fala das próprias tarefas. Cada evento é processado uma única vez.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** 44 (RT-02-08), 164 (C-01)
- **Pronto quando:** Processar o mesmo evento_id duas vezes deixa uma linha no espelho e resultado 'duplicado'. Um evento do Finance com sistema_dono 'Supply' fica 'origem_divergente' e não grava.
- **Itens do inventário:** I6, I17

### 46. Guardar a versão mais nova e marcar evento atrasado como velho  `RT-02-10`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Mesmo com eventos chegando fora de ordem, o Task Gifts sabe qual é a situação final de cada tarefa (concluída, cancelada ou reaberta) pela maior versão do dono. Ranking e extrato não oscilam com reenvio atrasado.

- **De (Task Gifts):** nenhuma (task_scores regravava a linha a cada conclusão: 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:307-317)
- **Para:** Task Gifts camada de pontos: visão tarefa_fato_atual em migration nova; edge/testes de referência em /home/user/promo-tarefas/edge/testes/ponte.test.ts:171-202
- **Como:** Criar a visão tarefa_fato_atual com DISTINCT ON (sistema_dono, tarefa_dono_id), ORDER BY versao_dono DESC. No empate de versão, o fechamento (concluida/cancelada) vence a reaberta, porque na troca direta o motor publica a reaberta e o novo final com o mesmo versao_dono (promo_tarefas_modelo.sql:536-538), e o final é a situação que vale. Eventos de atraso ficam fora da visão.
- **Regra de negócio:** Vale o maior versao_dono. Na troca direta de concluída para cancelada, a reabertura vem antes do novo fechamento.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 45 (RT-02-09)
- **Pronto quando:** Receber concluida v3 e depois reaberta v2 deixa a tarefa como concluída. Receber reaberta v4 e concluida v4 (troca direta) em qualquer ordem deixa a última situação certa.
- **Itens do inventário:** I6, I242

### 47. Dar sentido e referência ao extrato sem aceitar valor negativo  `RT-02-11`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

O extrato economy_grants passa a registrar também a devolução de pontos (reabertura e cancelamento) e o desconto por atraso. Cada linha continua com valor positivo, mas ganha um sentido (entra ou sai). Assim o saldo fecha e cada linha é auditável.

- **De (Task Gifts):** supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-62 (CHECK amount >= 0 em :48, UNIQUE em :50)
- **Para:** Task Gifts camada de pontos: migration nova alterando public.economy_grants
- **Como:** Adicionar sentido ('credito'|'debito', padrão 'credito'), referencia_grant_id (FK para a própria tabela, único quando preenchido, para no máximo um estorno por crédito), motivo (texto) e FK de user_id para profiles. Manter CHECK amount >= 0 e o UNIQUE atual. Criar a visão de saldo por pessoa como soma com sinal pelo sentido.
- **Regra de negócio:** Nenhum lançamento tem valor negativo. Cada crédito pode ter no máximo um estorno, e o estorno aponta para ele.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** 37 (RT-02-01)
- **Pronto quando:** As 4 linhas atuais continuam válidas como 'credito'. Um segundo estorno do mesmo crédito é recusado. amount = -1 é recusado. Num teste com perfil que começa em zero, a visão de saldo dos kinds 'task%' bate com a variação de profiles.xp/coins depois de crédito, estorno e atraso. O saldo geral continua em profiles: 26 de 29 funções não gravam no extrato e não há saldo de abertura.
- **Itens do inventário:** I38, I145, I288, I362

### 48. Ensinar o catálogo de valores a ler o fato de tarefa  `RT-02-12`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o catálogo de quem recebe e quanto não conhece tarefa e dá erro. Ele passa a responder para tarefa a partir do espelho local, sem depender de usuário logado, porque quem chama é o robô.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:57-180 (ramos dependem de auth.uid() em :165 e :174; 'evento desconhecido' em :176-178)
- **Para:** Task Gifts camada de pontos: nova versão de public.economy_reward_source com ramos 'task', 'task_estorno' e 'task_atraso'
- **Como:** No ramo 'task', o source_id é o evento_id: ler tarefa_fatos e devolver owner = perfil vinculado e valores da tabela de pesos (RT-04/C-05; até lá, valor de referência). Origem 'propria' ou ausente devolve 0. Os ramos de estorno e atraso seguem o mesmo padrão. Nenhum dos três usa auth.uid().
- **Regra de negócio:** Tarefa própria (ou sem origem) vale zero. O valor é decidido no servidor a partir do fato.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 44 (RT-02-08), 47 (RT-02-11)
- **Pronto quando:** economy_reward_source('task', <evento_id>) chamado como service_role sem JWT devolve o dono certo. Para tarefa própria devolve 0. Para evento_id inexistente devolve vazio, sem erro.
- **Itens do inventário:** I40, I145

### 49. Fechar o crédito da economia para o navegador  `RT-02-13`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Só o servidor pode lançar ponto de tarefa. Hoje qualquer pessoa logada pode chamar a função de crédito direto, o que abre caminho para forjar kind de tarefa. O front não usa essa chamada.

- **De (Task Gifts):** supabase/migrations/20261232060000_combo_e_kudos_tudo_no_servidor.sql:28-144 (GRANT para authenticated em :143-144; a 1ª versão em 20261230000000_economia_valor_no_servidor.sql:309-310 era só service_role)
- **Para:** Task Gifts camada de pontos: migration nova com REVOKE/GRANT de public.economy_credit e guarda dos kinds de tarefa
- **Como:** Voltar o EXECUTE de economy_credit para service_role (add_xp/add_coins continuam funcionando porque chamam por dentro como SECURITY DEFINER). Recusar kinds 'task%' quando auth.uid() não for nulo. Aplicar ou não o combo diário a ponto de tarefa conforme a decisão do dono (I9, em RT-00); o padrão é sem combo.
- **Regra de negócio:** Crédito de tarefa só nasce no servidor, a partir do evento.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 48 (RT-02-12), bloco RT-00
- **Pronto quando:** set role authenticated; select economy_credit(...,'task',...) dá insufficient_privilege. Os testes atuais de add_xp, kudos e missão continuam passando.
- **Itens do inventário:** I39, I145

### 50. Lançar crédito, estorno e débito de tarefa pela chave do evento  `RT-02-14`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cada fato vira no máximo um lançamento no extrato. A conclusão credita. A reabertura ou o cancelamento devolve exatamente o que aquela conclusão creditou. O atraso do dia desconta. O saldo do perfil só muda junto com a linha do extrato.

- **De (Task Gifts):** supabase/migrations/20261232060000_combo_e_kudos_tudo_no_servidor.sql:48-57 (INSERT ... ON CONFLICT DO NOTHING); 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:319-324 (escrevia direto no perfil, sem extrato)
- **Para:** Task Gifts camada de pontos: função tarefa_pontos_lancar(evento_id) em migration nova, chamada ao fim de tarefa_fato_processar
- **Como:** tarefa.concluida vai para economy_credit com kind 'task' (crédito, source_id = evento_id). economy_credit sempre soma no perfil (20261232060000:115-125) e aplica combo, então débito não passa por ela: criar economy_debit (só service_role), que grava a linha com sentido 'debito' e tira de profiles.xp/coins sem passar de zero, registrando o valor efetivamente tirado. tarefa.reaberta/cancelada que acha um crédito sem estorno da mesma tarefa gera 'task_estorno' (débito com referencia_grant_id). O valor do estorno é o amount gravado naquele crédito, com eventual bônus, e não é recalculado. tarefa.atrasada gera 'task_atraso' (débito, source_id = evento_id). O nível não cai com débito. As regras de valor ficam em RT-03/RT-04.
- **Regra de negócio:** A chave do extrato é o evento_id, não o id da tarefa: concluir de novo depois de reabrir é evento novo e credita de novo, porque o anterior foi estornado.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** 46 (RT-02-10), 49 (RT-02-13)
- **Pronto quando:** Concluir, reabrir e concluir de novo gera 2 créditos e 1 estorno, com saldo igual a 1 crédito. Reprocessar qualquer um dos três eventos não muda nada.
- **Itens do inventário:** I38, I39, I145, I288, I362

### 51. Descartar a conclusão pelo gestor que credita duas vezes  `RT-02-15`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Na função antiga, um gestor que conclui de novo uma tarefa já fechada soma XP e moedas outra vez. Nada disso é portado. No destino, só o sistema dono fecha tarefa, e cada fechamento é um evento com chave única no extrato.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-325 (a trava 'Tarefa já finalizada' em :252-254 só vale para quem não é gestor; soma no perfil em :319-324)
- **Para:** Task Gifts camada de pontos (lição registrada em docs/decisoes/ e teste em scripts/db-tests/tarefa-fatos.sql)
- **Como:** Registrar a lição e escrever o caso de teste: o mesmo evento entregue duas vezes (gestor ou robô) produz uma linha. Revogar o EXECUTE de complete_task_score para authenticated já nesta etapa e, junto, apagar o caminho do front que ainda chama a função: useCompleteTaskScore (src/hooks/usePositions.ts:174-194), positionsService.completeTaskScore (src/services/positionsService.ts:325-337) e os casos dela em src/test/positionsService.test.ts:219-230. Nenhuma tela usa o hook. O DROP fica em RT-01/RT-13.
- **Regra de negócio:** Gestor concluir duas vezes não credita duas vezes. O crédito é único por evento.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 50 (RT-02-14)
- **Pronto quando:** complete_task_score não é executável por authenticated. useCompleteTaskScore e completeTaskScore não existem mais no front. O teste 'mesmo evento duas vezes, uma linha no extrato' passa.
- **Itens do inventário:** I257

### 52. Tirar do navegador o dano no chefão por tarefa  `RT-02-16`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Hoje qualquer pessoa logada pode dar dano no chefão dizendo que concluiu uma tarefa, com qualquer id. E o front ainda manda o dano com uma chave diferente da do gatilho, o que dá dano em dobro. O dano por tarefa passa a vir só do servidor, depois do crédito aceito.

- **De (Task Gifts):** supabase/migrations/20260728125833_b6b2c15a-1960-4e13-9c2a-0cdff052ea01.sql:121-123 e 188-189 (origem 'task_score' aceita, EXECUTE para authenticated); src/services/positionsService.ts:330-333; src/services/bossBattleService.ts:128-134 (chave 'task_score:id' diferente de 'boss:task_score:id')
- **Para:** Task Gifts camada de pontos (guarda em deal_boss_damage e lição em docs/decisoes/); o gatilho novo a partir do crédito aceito fica em RT-10
- **Como:** Em deal_boss_damage, recusar _source = 'task_score' quando auth.uid() não for nulo (mesmo padrão de grant_scratch_card). Apagar a chamada de positionsService.ts:330-333. Fixar a chave futura como 'boss:task:{evento_id}' para RT-10.
- **Regra de negócio:** Dano no chefão por tarefa só a partir do evento no servidor, com chave única.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 50 (RT-02-14)
- **Pronto quando:** Como authenticated, deal_boss_damage(..., 'task_score', ...) dá insufficient_privilege. O front não chama mais o dano por tarefa, e o teste do bossBattleService foi ajustado.
- **Itens do inventário:** I283

### 53. Impedir avanço de missão por tarefa vindo do navegador  `RT-02-17`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

advance_mission aceita qualquer incremento sem conferir o fato. Se o indicador de tarefa concluída nascer em cima dela, qualquer pessoa marca tarefas que não fez. O indicador de tarefa só pode avançar no consumidor do evento.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:632-690 (advance_mission com incremento livre; guarda de colega em :661); src/services/missionsService.ts:275-290
- **Para:** Task Gifts camada de pontos (guarda em advance_mission e lição em docs/decisoes/); o avanço por conjunto de tarefas fica em RT-11 (etapa 172 C-09)
- **Como:** Recusar em advance_mission os metric_key de tarefa ('tarefa_%'/'task_%') quando auth.uid() não for nulo. Registrar que a etapa 172 deve usar uma função interna chamada por tarefa_pontos_lancar, com o evento_id como chave.
- **Regra de negócio:** Indicador de tarefa só avança no servidor, a partir de crédito de tarefa aceito.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 50 (RT-02-14)
- **Pronto quando:** Como authenticated, advance_mission(eu, 'tarefa_concluida', 5) devolve forbidden. Os metric_key atuais (kudos, quest) continuam funcionando nos testes de missionsService.
- **Itens do inventário:** I301

### 54. Garantir carta e raspadinha de tarefa só pela caixa de entrada  `RT-02-18`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** parcial

Mantém a proteção que já existe: ninguém ganha raspadinha dizendo 'concluí uma tarefa' pelo navegador. E garante que a origem 'task' de carta ou raspadinha só aparece quando a caixa de entrada processou um evento real, com o evento_id como referência.

- **De (Task Gifts):** scripts/db-tests/forjas-criticas.sql:270-300; supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:250-253; supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:38-56 (gatilho de pacote de cartas em task_scores)
- **Para:** Task Gifts scripts/db-tests/forjas-criticas.sql (caso 6a ampliado) e scripts/db-tests/tarefa-fatos.sql
- **Como:** Manter o caso grant_scratch_card('task', ...) com insufficient_privilege e somar dois casos: _grant_card_pack_internal(..., 'task', ...) não executável por authenticated, e um prêmio de origem 'task' com source_ref = evento_id existente em tarefa_fatos. A troca do gatilho de task_scores pelo do crédito aceito fica em RT-10.
- **Regra de negócio:** Origem 'task' de carta ou raspadinha só pela caixa de entrada de eventos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 45 (RT-02-09)
- **Pronto quando:** scripts/db-tests/rodar.sh <migration do bloco> scripts/db-tests/forjas-criticas.sql esquema-forjas-criticas.sql passa com os novos casos, e um prêmio 'task' sem evento no espelho é recusado.
- **Itens do inventário:** I359

### 55. Escrever o teste de banco ponta a ponta do fato de tarefa  `RT-02-19`

**Tipo:** portar_teste · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Prova, antes de ligar o destino Task_Gifts_V2 nos sistemas donos, que cada tarefa concluída, cancelada, reaberta ou atrasada conta uma única vez e certo. Prova também que nenhuma porta do navegador gera ponto de tarefa.

- **De (Task Gifts):** scripts/db-tests/forjas-criticas.sql:270-300 (modelo de teste com set role authenticated); referência de casos em /home/user/promo-tarefas/edge/testes/ponte.test.ts:171-202
- **Para:** Task Gifts scripts/db-tests/tarefa-fatos.sql (+ esquema-tarefa-fatos.sql, se o esquema mínimo não bastar) e um job novo em .github/workflows/ci.yml que roda scripts/db-tests/rodar.sh (hoje nenhum workflow roda db-tests)
- **Como:** Casos: reenvio vira 1 linha; reabrir e concluir de novo dá saldo de 1 crédito; troca direta para cancelada dá saldo 0; fora de ordem; tarefa própria dá 0; sem vínculo fica 'sem dono'; sistema falando de tarefa alheia é recusado; authenticated não grava em tarefa_fatos/economy_grants nem chama economy_credit 'task'; atraso no mesmo dia vira 1 débito.
- **Regra de negócio:** Uma vez só, com dados do dono, e só pelo servidor.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** 50 (RT-02-14), 51 (RT-02-15), 52 (RT-02-16), 53 (RT-02-17), 54 (RT-02-18)
- **Pronto quando:** scripts/db-tests/rodar.sh roda tarefa-fatos.sql com os 9 casos verdes. O job novo do ci.yml executa esse teste e trava o merge quando algum caso falha.
- **Itens do inventário:** I362, I257, I283, I301, I359

### 56. Publicar o contrato do consumidor de pontos de tarefa  `RT-02-20`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Deixa num só lugar, em linguagem simples, o que o Task Gifts recebe, como guarda e como pontua: eventos assinados, chaves, kinds do extrato e as quatro lições antifraude. Quem mexer em qualquer sistema dono ou jogo sabe a regra sem ler código.

- **De (Task Gifts):** nenhuma
- **Para:** doc do ecossistema (promo-ecossistema-docs ECOSSISTEMA/sistemas/Task_Gifts_V2.md) + promo-tarefas contratos/registro.json (destino Task_Gifts_V2 já listado em :341-425)
- **Como:** Escrever a seção 'Consumidor de pontos de tarefa' com a tabela evento → espelho → kind/source_id, o de-para de RT-02-03, os campos novos do contrato (criador, motivo da devolução) e as lições (crédito, dano e missão só no servidor; gestor não credita duas vezes; carta/raspadinha 'task' só pela caixa de entrada). Ligar o texto às etapas 164-166 e 175.
- **Regra de negócio:** Ponto por tarefa só nasce do evento do sistema dono, uma vez por evento, e nunca do navegador.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2, promo-tarefas (todos os sistemas donos)
- **Depende de:** 55 (RT-02-19)
- **Pronto quando:** A seção está publicada, cita os arquivos de teste e as migrations criadas neste bloco e foi conferida contra o registro.json.
- **Itens do inventário:** I6, I38, I145, I257, I283, I301, I359, I362


---

## Bloco RT-03 — Regras de pontos por tarefa portadas para a camada de pontos lendo tarefa.concluida/cancelada/reaberta (complementa C-02, C-04, C-06)

_Efeito no negócio: a pessoa ganha ou perde pontos pela tarefa do jeito combinado, sem depender de clique no navegador. Reescrever complete_task_score como consumidor do evento: no prazo ganha o valor cheio (padrão 50 XP/25 moedas como rascunho), atrasada ganha com desconto e metade das moedas, atraso medido pelo dono da tarefa em horas úteis (descarta horas corridas e a declaração 'no prazo' feita pelo colaborador), saldo do perfil nunca negativo. Aplicar as regras aprovadas: tarefa criada para si mesma não gera ponto nem penalidade; valor por tipo de tarefa, cargo e origem (regra/atribuída). Cancelada e reaberta estornam pelo mesmo extrato. Retrabalho e rejeitada só pontuam depois que a devolução existir no motor (RT-05). Copiar o padrão 'efeito só com crédito novo' da conclusão de missão. Separar o contador de tarefas do contador 'missões concluídas' (hoje somado por complete_task_score e pela tela de missões) e usar a contagem do extrato. Descartar completeTaskScore pelo navegador e a tabela de ganho/perda que o remetente externo escolhia._

### 57. Aprovar com o dono os valores de partida dos pontos por tarefa  `RT-03-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

O dono aprova, como teste revisável (decisão 4 da análise), quanto vale uma tarefa: no prazo 50 XP e 25 moedas; atrasada com desconto de 25 XP e metade das moedas. Junto, corrige um erro escondido no rascunho antigo: a tarefa atrasada era descontada duas vezes (com modelo: recompensa menos 2x o desconto; sem modelo: ganhava 25 e perdia 25, líquido zero de XP).

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-305; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:266-281
- **Para:** doc do ecossistema (Task_Gifts_V2.md, seção de pontos por tarefa) + ata de decisões do RT-00
- **Como:** Apresentar a tabela antiga (com modelo e sem modelo) lado a lado com a proposta 'desconto uma vez só' e registrar o sim ou não do dono. Amarrar à decisão 3 da análise (atraso): se a resposta for (a), o desconto entra uma vez, na conclusão; se for (b), o desconto diário vem pelo tarefa.atrasada (plano 166/C-03, RT-04) e a conclusão atrasada paga o valor cheio, para não descontar duas vezes. Incluir a pergunta se o multiplicador de combo do economy_credit (20261232060000_combo_e_kudos_tudo_no_servidor.sql:89-114, até o dobro) também vale para tarefa. Recomendação: não, para que o valor aprovado seja o valor pago.
- **Regra de negócio:** No prazo = valor cheio; atrasada = valor menos o desconto de atraso, aplicado uma vez, e metade das moedas; tarefa sem tipo cadastrado usa o padrão 50 XP/25 moedas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** Ata com os valores aprovados (no prazo, atrasada, moedas, combo sim/não) e a correção do desconto duplo registrada como decisão, citando 20261228170000:278-281 e 319-325.
- **Itens do inventário:** I12, I253, I254, I367, I369, I78

### 58. Decidir o que acontece com o desconto que passaria de zero  `RT-03-02`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Hoje o saldo para em zero e o resto do desconto some sem registro, o que impede conferir saldo contra extrato. O dono decide se o resto é perdoado (mas fica escrito no extrato) ou fica devido para o próximo ganho. Também decide se o estorno de uma tarefa reaberta pode baixar o nível da pessoa (hoje o nível nunca desce).

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:319-325; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:183-189; supabase/migrations/20261232060000_combo_e_kudos_tudo_no_servidor.sql:116-118
- **Para:** ata de decisões do RT-00 + doc do ecossistema (Task_Gifts_V2.md)
- **Como:** Pergunta fechada com duas opções e recomendação: saldo mostrado nunca negativo, extrato grava o valor pedido e o valor efetivamente descontado; nível não desce no estorno.
- **Regra de negócio:** Saldo do perfil nunca fica negativo; o extrato sempre mostra quanto foi pedido e quanto foi descontado de fato.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** Decisão registrada com a opção escolhida (perdoar com registro ou deixar devido) e a regra do nível no estorno.
- **Itens do inventário:** I259

### 59. Confirmar que retrabalho e rejeição não mexem em pontos até a devolução existir  `RT-03-03`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

O Task Gifts antigo tirava 50 XP no retrabalho e todo o XP na rejeição, mas a tarefa devolvida ficava presa (o colaborador não conseguia entregar de novo). O dono confirma que, por enquanto, só existem pontos de conclusão e estorno; retrabalho e rejeição só pontuam quando a devolução com motivo existir no motor (RT-06) e ele aprovar os valores.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:241-256,282-289,302-304,316
- **Para:** ata de decisões do RT-00 (decisão 6 da análise)
- **Como:** Registrar a decisão 6 (opção a) e anotar que o texto do escopo cita RT-05, mas a devolução com motivo está no RT-06. Guardar os valores antigos (−50 retrabalho, −valor inteiro na rejeição) só como referência.
- **Regra de negócio:** Sem evento de devolução no ecossistema, não há desconto por retrabalho nem por rejeição; quem revisa é o chefe imediato no sistema dono, nunca 'qualquer gestor'.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** bloco RT-00
- **Pronto quando:** Decisão 6 registrada; nenhuma etapa deste bloco cria débito de retrabalho ou rejeição.
- **Itens do inventário:** I14, I258, I256

### 60. Criar a tabela de valores por tipo de tarefa, cargo e origem  `RT-03-04`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Os valores deixam de estar escritos dentro da função e passam para uma tabela que o dono pode revisar: valor no prazo, desconto de atraso e moedas por tipo de tarefa, com multiplicador por cargo e linha só para origem 'regra' e 'atribuida'. É a peça concreta da tabela pedida na etapa 169 (C-06); as faixas de antecipação e atraso ficam no RT-04.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:294-305; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_valores.sql (camada de pontos)
- **Como:** Criar tarefa_pontos_valores (tipo, cargo nulo = todos, origem, xp, moedas, desconto_atraso, aprovado_por) semeada com a linha padrão aprovada em RT-03-01, sem copiar position_task_templates. Tipo sem linha usa o padrão e entra na lista 'classificar tipo' da etapa 169.
- **Regra de negócio:** Valor vem do tipo da tarefa (campo tipo do evento) e do cargo vindo do DP V3, não do modelo por cargo antigo; origem 'propria' não tem linha de valor.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 57 (RT-03-01), bloco RT-02
- **Pronto quando:** Tabela criada, com leitura liberada para autenticados e escrita só por função. A linha padrão 50/25/25 existe. A leitura de um tipo que não existe devolve a linha padrão, e quem grava esse tipo na lista 'classificar tipo' é o consumidor (RT-03-11), não a consulta.
- **Itens do inventário:** I367, I369, I253

### 61. Escrever a função que calcula o valor de uma conclusão  `RT-03-05`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Uma função única decide quanto a conclusão vale, a partir do que o evento traz: atraso_horas_uteis igual a zero paga o valor cheio; maior que zero paga o valor menos o desconto (uma vez só) e metade das moedas. A pessoa recebe o valor combinado, sem o desconto duplicado do código antigo.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-305
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_calculo.sql (função tarefa_pontos_calcular)
- **Como:** Função SQL STABLE e sem escrita (lê a tabela do RT-03-04, por isso não pode ser IMMUTABLE). Recebe tipo, cargo, origem e atraso_horas_uteis e devolve xp, moedas, motivo e um sinal 'tipo_sem_valor'. O ramo CASE de 20261228170000:273-305 vira essa conta, sem rework e sem rejected. Quem grava o tipo desconhecido é o consumidor.
- **Regra de negócio:** No prazo (atraso_horas_uteis = 0) ou sem prazo (atraso nulo) = valor cheio. Atrasada = max(0, valor − desconto) e metade das moedas, com o desconto contado uma única vez e só se a decisão 3 for (a). Se o dono escolher o desconto diário (C-03/RT-04), a conclusão atrasada paga o valor cheio.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 60 (RT-03-04)
- **Pronto quando:** Chamadas de teste: atraso 0 devolve 50/25; atraso nulo devolve 50/25; atraso 3 devolve 25 XP e 12 moedas (com moedas 25), nunca 0 XP por desconto duplo; origem propria devolve 0/0; tipo inexistente devolve o padrão com tipo_sem_valor = verdadeiro.
- **Itens do inventário:** I12, I253, I254, I78

### 62. Aplicar a regra 'tarefa criada para si mesma não pontua'  `RT-03-06`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Tarefa com origem 'propria' ou sem origem (produtor antigo) entra no extrato com valor zero e motivo 'tarefa própria não pontua', sem ganho e sem penalidade. Assim ninguém cria tarefas para si mesmo para juntar pontos.

- **De (Task Gifts):** nenhuma (complete_task_score não tinha a trava: 20261228170000:241-256)
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_calculo.sql (ramo de origem)
- **Como:** Ler dados.origem do evento (sql/promo_tarefas_modelo.sql:550-561 no promo-tarefas, já publicado na 0.15.1) e gravar linha zero; só 'regra' e 'atribuida' seguem para o cálculo de RT-03-05.
- **Regra de negócio:** Regra aprovada 1: tarefa criada para si mesma não gera ponto nem penalidade; origem ausente vale como própria.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 61 (RT-03-05)
- **Pronto quando:** Evento com origem propria e evento sem origem geram linha de valor 0 com o motivo; regra e atribuida geram valor da tabela.
- **Itens do inventário:** I12, I96

### 63. Descartar o atraso em horas corridas e o 'declarei no prazo'  `RT-03-07`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O Task Gifts não mede mais atraso nem aceita que alguém diga se entregou no prazo. Quem mede é o sistema dono da tarefa, em horas úteis (08h-18h, seg-sex, sem feriado), contra o prazo de antes do clique. Atraso de fim de semana deixa de punir e o gestor não consegue mais declarar 'no prazo' depois do vencimento.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:262-271
- **Para:** nenhum (o consumidor lê atraso_horas_uteis do evento)
- **Como:** Registrar no cabeçalho da migration do consumidor que nenhum cálculo now()-deadline é feito e que o parâmetro de status escolhido por quem chama não existe; a trava de prazo já está em tarefas_pode_mudar_prazo (promo_tarefas_modelo.sql:107-127).
- **Regra de negócio:** O consumidor nunca recalcula atraso: vale atraso_horas_uteis do tarefa.concluida v2; ninguém declara o próprio desfecho.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 61 (RT-03-05)
- **Pronto quando:** Busca por 'EXTRACT(EPOCH' e por parâmetro p_status no código novo da camada de pontos não retorna nada.
- **Itens do inventário:** I13, I255, I261, I368, I97

### 64. Criar o registro de estado de pontos por tarefa  `RT-03-08`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Cada tarefa de cada sistema tem uma linha que diz qual foi o último evento final aplicado, de qual versão, e quanto ela creditou. É o que permite estornar exatamente o que foi pago e ignorar eventos atrasados.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:307-317 (task_scores gravava status e valores na própria linha)
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_estado.sql
- **Como:** Tabela tarefa_pontos_estado com chave (sistema_dono, tarefa_dono_id), versao_dono vigente, status vigente, xp e moedas creditados e chave do extrato; leitura com SELECT ... FOR UPDATE no consumidor (o antigo não travava a linha).
- **Regra de negócio:** Vale o evento final de maior versao_dono para cada tarefa (contrato tarefa.concluida v2).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-02
- **Pronto quando:** Tabela criada sem escrita para authenticated; índice único em (sistema_dono, tarefa_dono_id).
- **Itens do inventário:** I11, I252

### 65. Ensinar o extrato a reconhecer o fato 'tarefa concluída'  `RT-03-09`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

O crédito de tarefa passa pelo mesmo caminho dos outros prêmios: o extrato só paga se existir o fato (evento aceito na caixa de entrada) e só para o dono do fato. Fecha a porta de crédito direto no perfil que o código antigo usava.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:57-182 (última versão de economy_reward_source, com os ramos trail e trail_finish; ramo 'duel' em :115-121); REVOKE e GRANT em 20261238060000_duelos_encerrados_no_servidor.sql:148-149
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_fonte.sql (novo ramo 'tarefa' em economy_reward_source)
- **Como:** Partir da última versão (20261245010000:57-182) e acrescentar o ramo p_kind='tarefa', seguindo o padrão do ramo 'duel': acha o evento aceito pela chave tarefa:{id}:v{versao}, liga o perfil ao responsavel_colaborador_id (RT-02) e devolve os valores do RT-03-05. Atualizar o HINT da exceção e reaplicar o REVOKE de authenticated e o GRANT para service_role.
- **Regra de negócio:** Sem fato prévio para aquele perfil, não há crédito.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 61 (RT-03-05), 62 (RT-03-06), bloco RT-02
- **Pronto quando:** economy_reward_source('tarefa', chave) devolve dono e valores para evento existente e nada para chave inexistente ou de outro perfil.
- **Itens do inventário:** I11, I367

### 66. Permitir estorno no extrato com a mesma chave do crédito  `RT-03-10`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o extrato só aceita valores positivos (amount >= 0) e não tem como devolver um crédito. Esta etapa cria o estorno: uma linha que desfaz exatamente um crédito anterior, uma vez só, e baixa o saldo do perfil.

- **De (Task Gifts):** supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-51; supabase/migrations/20261232060000_combo_e_kudos_tudo_no_servidor.sql:28-136
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_estorno.sql (função economy_reverse)
- **Como:** Função economy_reverse(user, kind, source_id) que grava kind 'tarefa_estorno' com o mesmo source_id e o amount do crédito original (trava UNIQUE igual à de :50), baixa xp/moedas com o piso decidido em RT-03-02 e grava pedido x efetivo. O débito por atraso fica no RT-04 e reaproveita esta função.
- **Regra de negócio:** Estorno só existe se houve crédito; um crédito estorna uma vez; saldo não fica negativo e o extrato mostra o valor efetivo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 58 (RT-03-02), 65 (RT-03-09)
- **Pronto quando:** Estornar duas vezes a mesma chave gera uma linha só; estornar chave sem crédito não muda nada; saldo de perfil com 10 XP e estorno de 50 fica 0 e o extrato mostra 50 pedido/10 efetivo.
- **Itens do inventário:** I259, I11

### 67. Reescrever complete_task_score como consumidor de tarefa.concluida  `RT-03-11`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A pessoa ganha os pontos da tarefa quando o sistema dono avisa que ela foi concluída, sem ninguém clicar no Task Gifts. Cada evento credita uma vez só, pelo extrato, e o nível é recalculado; a função antiga creditava de novo se o gestor repetisse a conclusão.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-348
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_consumidor.sql (função tarefa_pontuar_evento, chamada pela caixa de entrada do RT-02)
- **Como:** Para cada evento tarefa.concluida aceito: trava a linha de RT-03-08, aplica a origem (RT-03-06), chama economy_credit(perfil,'tarefa',chave,'xp') e 'coins' e grava o estado. Nada de UPDATE direto em profiles nem INSERT em task_penalties.
- **Regra de negócio:** Crédito único por chave tarefa:{id}:v{versao}; só origem regra/atribuida; responsável vazio ninguém pontua.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 64 (RT-03-08), 65 (RT-03-09), bloco RT-02
- **Pronto quando:** O mesmo evento processado duas vezes gera um crédito de XP e um de moedas no extrato; o perfil sobe uma vez; evento sem responsável fica só no registro de auditoria.
- **Itens do inventário:** I11, I252, I257

### 68. Estornar os pontos quando a tarefa é reaberta  `RT-03-12`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Se a tarefa concluída é reaberta no sistema dono, os pontos daquela conclusão saem do saldo, pelo mesmo extrato. Concluir de novo depois paga de novo uma vez, então um vai-e-volta não deixa saldo a mais.

- **De (Task Gifts):** nenhuma (complete_task_score e complete_external_task não estornavam: 20261228170000:307-325; 20251223004907:282-299)
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_consumidor.sql (ramo tarefa.reaberta)
- **Como:** tarefa.reaberta v1 com versao_dono maior ou igual à vigente chama economy_reverse com a chave do crédito guardada em RT-03-08 e zera o estado; nova conclusão usa a nova versão (chave nova).
- **Regra de negócio:** Reabrir estorna exatamente o que a conclusão creditou (etapa 165 C-02).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 66 (RT-03-10), 67 (RT-03-11)
- **Pronto quando:** Concluir, reabrir e concluir de novo uma tarefa atribuída deixa no extrato crédito, estorno e crédito, com saldo final igual a um crédito.
- **Itens do inventário:** I11, I252

### 69. Tratar a tarefa cancelada sem crédito e com estorno do que havia  `RT-03-13`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Tarefa cancelada não rende ponto. Se ela tinha sido concluída antes e trocada direto para cancelada, o crédito anterior é estornado e o motivo do cancelamento aparece no extrato.

- **De (Task Gifts):** nenhuma
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_consumidor.sql (ramo tarefa.cancelada)
- **Como:** tarefa.cancelada v2: se o estado vigente tem crédito de versão menor ou igual, chama economy_reverse; grava status cancelada e motivo_cancelamento (campo do contrato v2).
- **Regra de negócio:** Cancelada nunca credita; troca concluída→cancelada substitui a conclusão.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 68 (RT-03-12)
- **Pronto quando:** Concluída depois cancelada termina com saldo zero e linha de estorno com o motivo; cancelada sem conclusão anterior não gera linha de valor.
- **Itens do inventário:** I11, I252

### 70. Garantir que eventos fora de ordem não paguem errado  `RT-03-14`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

A entrega dos eventos não garante ordem. O consumidor aplica só o evento de maior versão de cada tarefa e registra os mais velhos sem efeito, para que uma conclusão atrasada não reponha pontos de uma tarefa já cancelada.

- **De (Task Gifts):** nenhuma
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_consumidor.sql
- **Como:** Comparar versao_dono do evento com a vigente em RT-03-08: menor = grava 'ignorado por versão'; mesma versão com reaberta+final na mesma transação do dono = aplica estorno e depois o novo final.
- **Regra de negócio:** Vale o evento final de maior versao_dono por tarefa_dono_id.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 69 (RT-03-13)
- **Pronto quando:** Receber cancelada(v3) antes de concluida(v2) deixa saldo zero; receber reaberta e concluida da mesma versão em qualquer ordem dá o mesmo saldo.
- **Itens do inventário:** I11

### 71. Aplicar ao crédito de tarefa as decisões de combo e de nível  `RT-03-15`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje todo crédito de XP passa pelo combo do dia e pode até dobrar. Sem esta etapa, uma tarefa aprovada a 50 XP pode pagar 100, e o valor que o dono aprovou deixa de ser o valor pago. Aqui entram em código a decisão do RT-03-01 (combo vale ou não para tarefa) e a do RT-03-02 (nível desce ou não no estorno).

- **De (Task Gifts):** supabase/migrations/20261232060000_combo_e_kudos_tudo_no_servidor.sql:89-120 (economy_credit soma uma ação no combo do dia, aplica multiplicador de até 2x a todo crédito de XP e só deixa o nível subir em :118)
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_combo_nivel.sql (economy_credit e economy_reverse)
- **Como:** Em economy_credit, quando p_kind='tarefa' e o dono tiver dito não ao combo, pular o bloco de :89-114 (sem multiplicador e sem somar ação em user_combos) e creditar o valor puro. Em economy_reverse, recalcular o nível com a fórmula de :118 só se o dono aprovou que o nível desce; senão, manter GREATEST(level, ...). Reaplicar REVOKE e GRANT das duas funções.
- **Regra de negócio:** Valor pago por tarefa = valor da tabela aprovada, sem combo, salvo decisão em contrário do dono. O estorno segue a regra de nível registrada no RT-03-02.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 57 (RT-03-01), 58 (RT-03-02), 66 (RT-03-10)
- **Pronto quando:** Com combo de 2x ativo no dia, concluir uma tarefa de 50 XP grava 50 no extrato (ou 100, se o dono aprovou o combo) e não muda user_combos.actions_count. Um estorno que leva o XP abaixo do limiar do nível segue a decisão registrada no RT-03-02.
- **Itens do inventário:** I12, I367, I259

### 72. Deixar retrabalho e rejeição sem pontos até a devolução existir  `RT-03-16`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Enquanto o motor não publicar a devolução com motivo, o consumidor trata toda reabertura só como estorno e não desconta retrabalho. Quando o RT-06 entregar a devolução, os valores de retrabalho/rejeição entram como linha da tabela de valores aprovada pelo dono.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:282-289,302-304,316
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_consumidor.sql (comentário e ramo vazio) + promo-tarefas contratos/eventos/tarefa.reaberta (motivo, via RT-06)
- **Como:** Ramo reservado no consumidor que ignora qualquer 'motivo' de devolução e documenta o gatilho de ligar; nenhuma contagem de retrabalho no perfil.
- **Regra de negócio:** Sem devolução no motor, retrabalho e rejeição não pontuam (decisão 6, opção a).
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 59 (RT-03-03), 68 (RT-03-12), bloco RT-06
- **Pronto quando:** Reabertura com qualquer motivo gera só o estorno; nenhuma linha de desconto de retrabalho existe no extrato.
- **Itens do inventário:** I14, I258, I256

### 73. Disparar os efeitos só quando o crédito for novo, dentro do banco  `RT-03-17`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Aviso, missão do dia, conquistas e o gancho dos jogos acontecem uma vez só, e só se o crédito da tarefa for novo. Ficam no mesmo passo do crédito, no banco, para não se perderem se uma aba fechar (o defeito da conclusão de missão).

- **De (Task Gifts):** src/services/questsService.ts:217-296 (curto-circuito 'already' em :235-240); src/services/profilesService.ts:264-270
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_efeitos.sql (gancho tarefa_credito_aceito)
- **Como:** Copiar a ideia do 'if (credit.already) return' para SQL: só quando economy_credit devolve already=false o consumidor grava aviso e chama um único gancho tarefa_credito_aceito; RT-10 liga chefão/guerra/cartas nele com chave única 'boss:tarefa:{sistema}:{id}:v{versao}'.
- **Regra de negócio:** Efeito só com crédito novo; repetição de evento não repete aviso nem dano.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 67 (RT-03-11)
- **Pronto quando:** Processar o mesmo evento duas vezes gera um aviso e uma chamada ao gancho; estorno não dispara efeito de ganho.
- **Itens do inventário:** I123, I204, I308, I144

### 74. Contar tarefas concluídas pelo extrato, separado das missões  `RT-03-18`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O número de tarefas concluídas de cada pessoa passa a sair do extrato (créditos de tarefa menos estornos), num lugar próprio. O contador 'missões concluídas' deixa de ser somado pela tarefa, e ninguém consegue inflar o número pelo navegador.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:323; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:296
- **Para:** task_gifts_v2/supabase/migrations/<novo>_tarefa_pontos_contagem.sql (visão tarefas_concluidas_por_perfil)
- **Como:** Visão sobre economy_grants filtrando credit='xp' (cada evento grava duas linhas, uma de xp e outra de moedas): conta kind 'tarefa' menos 'tarefa_estorno' por perfil e período. A divisão entre no prazo e atrasada vem do tarefa_pontos_estado (RT-03-08), porque economy_grants não tem coluna de motivo. Leitura liberada para quem já lê o extrato e para service_role (edges). O consumidor nunca toca profiles.quests_completed.
- **Regra de negócio:** Total de tarefas = conclusões creditadas não estornadas; tarefa própria conta à parte (valor zero) e não entra no índice de desempenho.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 68 (RT-03-12)
- **Pronto quando:** Concluir 2 tarefas e reabrir 1 mostra 1 na visão; profiles.quests_completed não muda.
- **Itens do inventário:** I217, I260, I28

### 75. Trocar a fonte do alto potencial e dos selos que contam ações de PDI e feedbacks 360  `RT-03-19`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quem conclui ações de PDI e responde feedback 360 continua ganhando os selos e o peso no índice de alto potencial. A contagem passa a vir das tarefas concluídas desses tipos, e não das tabelas antigas, que ficam congeladas.

- **De (Task Gifts):** src/services/highPotentialService.ts:125-140 (pdiProgress por development_plan_actions) e :185-190 (feedbacksGiven por feedback_requests); src/services/behavioralBadges/index.ts:40,112 e src/services/behavioralBadges/badges.ts:207,218,229 (selos por 3/10/25 ações de PDI)
- **Para:** camada de pontos do Task Gifts (leitura do espelho de tarefas tipo acao_pdi e feedback_360)
- **Como:** Trocar as três consultas por leitura do espelho local de tarefas (RT-02-08) filtrado por tipo e responsável, mantendo os limiares 3/10/25 e a fórmula do pilar.
- **Regra de negócio:** Só conta ação concluída e aceita; tarefa cancelada ou reaberta sai da contagem.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 44 (RT-02-08), 152 (RT-07-06), 159 (RT-07-13)
- **Pronto quando:** Testes de serviço: 3 tarefas acao_pdi concluídas desbloqueiam o 1º selo; reabrir uma tira o progresso; o alto potencial lê o espelho e não development_plan_actions nem feedback_requests.
- **Itens do inventário:** NOVO-04

### 76. Aplicar no consumidor a regra de coexecutor e de troca de responsável  `RT-03-20`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O crédito e o débito caem em quem o dono decidiu. A troca de responsável no meio do atraso não joga o atraso inteiro no novo dono.

- **De (Task Gifts):** nenhuma
- **Para:** camada de pontos do Task Gifts (consumidor de tarefa.concluida/atrasada/atualizada) e contrato do promo-tarefas (lista de participantes e histórico de responsável)
- **Como:** O consumidor lê do evento a lista de participantes e o responsável de cada período (tarefa.atualizada com responsável anterior e novo) e grava no registro de estado (RT-03-08) quem respondia em cada dia. O débito diário usa esse registro.
- **Regra de negócio:** Conforme a RT-03-29.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** RT-03-29, 64 (RT-03-08), 93 (RT-04-09)
- **Pronto quando:** Teste de banco: tarefa trocada de responsável no 2º dia de atraso gera 2 débitos para o primeiro e, depois da carência, débitos para o segundo; coexecutor recebe conforme a decisão.
- **Itens do inventário:** NOVO-13

### 77. Descartar a conclusão e pontuação de tarefa pelo navegador  `RT-03-21`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Sai o caminho em que a tela concluía a tarefa, escolhia o desfecho e golpeava o chefão. Ninguém chamava, mas se fosse ligado daria dano em dobro (chave 'task_score:' na tela e 'boss:task_score:' no gatilho) e pagaria tarefa própria.

- **De (Task Gifts):** src/services/positionsService.ts:325-338; src/hooks/usePositions.ts:175-194
- **Para:** nenhum (pontos saem do consumidor de eventos)
- **Como:** Apagar completeTaskScore e useCompleteTaskScore e os toasts '+X XP/-X XP'; o efeito de jogo fica no gancho de RT-03-17.
- **Regra de negócio:** Ponto de tarefa nunca depende de clique no Task Gifts.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 73 (RT-03-17)
- **Pronto quando:** Busca por completeTaskScore e useCompleteTaskScore em src/ não retorna nada, e os dois casos de src/test/positionsService.test.ts:219-230 foram removidos. complete_task_score só some de src/integrations/supabase/types.ts:11880 quando os tipos forem regerados depois do RT-03-22. Build e testes passam.
- **Itens do inventário:** I96, I185

### 78. Descartar a função antiga complete_task_score no banco  `RT-03-22`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A função que creditava direto no perfil, deixava o gestor pagar duas vezes e permitia 'qualquer gestor' rejeitar sai do banco. A regra de valor já foi levada para RT-03-05 e a de quem revisa vai para o motor (RT-06).

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-348; supabase/migrations/20261226120000_revoga_execute_anon_security_definer.sql:56,132-134
- **Para:** task_gifts_v2/supabase/migrations/<novo>_remove_complete_task_score.sql
- **Como:** REVOKE EXECUTE de authenticated e DROP FUNCTION depois de RT-03-21; task_penalties e o gatilho boss_hook_task_scores ficam para o RT-10/RT-13 desligarem junto com task_scores.
- **Regra de negócio:** Uma única porta de pontos por tarefa: o consumidor de eventos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 77 (RT-03-21), 67 (RT-03-11)
- **Pronto quando:** Consulta a pg_proc não encontra complete_task_score; src/integrations/supabase/types.ts foi regerado sem a entrada complete_task_score.
- **Itens do inventário:** I11, I252, I257, I97, I256

### 79. Descartar a tabela de ganho e perda escolhida pelo remetente externo  `RT-03-23`

**Tipo:** descartar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A função complete_external_task pagava conforme o desfecho que o sistema de fora dizia e ignorava o próprio cálculo de atraso: 'no prazo' para tarefa atrasada pagava cheio. Só a tabela de valores foi aproveitada como ponto de partida; a mecânica não volta.

- **De (Task Gifts):** supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:229-327
- **Para:** nenhum (os valores viraram rascunho em RT-03-01; a remoção da API externa é do RT-01)
- **Como:** Registrar no RT-01 que esta função sai junto com a API externa e que nenhuma regra dela foi portada além dos valores de RT-03-01.
- **Regra de negócio:** O desfecho nunca é informado por quem chama; vem do evento medido pelo dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 57 (RT-03-01), bloco RT-01
- **Pronto quando:** Cartão do RT-01 cita a função como removida; nenhuma migration nova chama complete_external_task.
- **Itens do inventário:** I78

### 80. Escrever o teste de banco do consumidor de pontos  `RT-03-24`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Prova automática de que a pessoa ganha e perde pontos do jeito combinado: regra e atribuída pagam; própria e sem origem não; atrasada desconta uma vez; reabrir estorna; cancelar zera; evento fora de ordem e duplicado não pagam a mais.

- **De (Task Gifts):** src/test/questCreditadaUmaVez.test.ts:63-92
- **Para:** task_gifts_v2/supabase/tests/tarefa_pontos_consumidor.test.sql (ou src/test/tarefaPontos.test.ts)
- **Como:** Adaptar os dois casos do teste de missão (primeira vez e repetida) para eventos de tarefa e somar os casos da etapa 165 (4 origens, reabrir, cancelar fora de ordem), espelhando promo-tarefas edge/testes/idempotencia.test.ts:57-118. Seguir o padrão de supabase/tests/climate (stubs.sql + assertions.sql em Postgres 16 descartável, executado por scripts/climate-sql-check/run.sh). Criar scripts/tarefa-pontos-sql-check/run.sh, que roda todos os supabase/tests/tarefa_pontos_*.test.sql (inclusive os de RT-03-25, 26 e 27), e um passo no .github/workflows/ci.yml que o chame.
- **Regra de negócio:** Crédito único por evento; estorno exato; origem própria não pontua.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 70 (RT-03-14), 71 (RT-03-15), bloco RT-12
- **Pronto quando:** O passo novo do ci.yml roda scripts/tarefa-pontos-sql-check/run.sh, e a suíte (pelo menos 8 casos, mais os arquivos de RT-03-25, 26 e 27) passa na PR; uma falha proposital num caso deixa o CI vermelho.
- **Itens do inventário:** I337, I257

### 81. Desligar o job de limpeza de idempotência e apagar a função junto com a tabela  `RT-03-25`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A limpeza das entradas antigas do Bitrix não deixa um alarme falso tocando a cada duas horas, que acabaria escondendo falhas reais de outros jobs.

- **De (Task Gifts):** supabase/migrations/20260520163657_25dfdf55-387e-4b6a-87a8-b1fb2491ce04.sql:26 (cleanup_expired_idempotency_keys); supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:111-112 (cron 'cleanup-idempotency-keys' a cada 2 h); supabase/migrations/20260711153125_3080af6a-d23d-4b9b-ba1f-02dba6d44dd4.sql:25; supabase/migrations/20260522143342_97cca971-5225-43e6-9969-c31483764926.sql:7
- **Para:** Task Gifts V2 (migration nova do RT-01)
- **Como:** Na mesma migration da RT-01-17: cron.unschedule('cleanup-idempotency-keys') se existir, DROP FUNCTION cleanup_expired_idempotency_keys() e depois DROP TABLE webhook_idempotency.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 31 (RT-01-17)
- **Pronto quando:** cron.job sem 'cleanup-idempotency-keys'; a função não existe; o vigia dos jobs fica 24 h sem falha nova.
- **Itens do inventário:** NOVO-22

### 82. Separar os testes das cinco estruturas entre portar para o motor e apagar  `RT-03-26`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Os testes que provam regra de negócio (prioridade padrão, recusa de fator vazio, erro propagado) passam a valer para a criação de tarefa. Os que só testam gravação nas tabelas antigas saem, para a suíte não ficar verde testando código morto.

- **De (Task Gifts):** src/test/postmortemActionsService.test.ts:23-62; src/test/actionPlansService.test.ts; src/test/actionPlanGeneratorService.test.ts:22-66; src/test/developmentPlanService.test.ts; src/test/pdiService.test.ts; src/test/checkinsService.test.ts; src/test/feedback360Flow.test.tsx
- **Para:** promo-tarefas edge/testes e testes de tela do sistema dono; remoção no Task Gifts
- **Como:** Classificar cada caso: regra (portar para o teste de criação de tarefa do tipo correspondente) ou gravação (apagar junto com o serviço). Anotar o mapa caso→teste novo no mapa da RT-12-24.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2
- **Depende de:** 162 (RT-07-16), 272 (RT-12-24)
- **Pronto quando:** Os sete arquivos estão classificados; os casos de regra estão no promo-tarefas e verdes; os demais foram apagados sem baixar a cobertura das regras.
- **Itens do inventário:** NOVO-09

### 83. Testar que quem conclui não escolhe se foi no prazo  `RT-03-27`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Garante que o valor depende só do atraso medido pelo dono: tarefa que venceu na sexta e foi concluída na segunda de manhã, sem hora útil perdida, recebe valor cheio; não existe parâmetro de 'no prazo' a declarar.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:262-271
- **Para:** task_gifts_v2/supabase/tests/tarefa_pontos_atraso.test.sql
- **Como:** Montar eventos com atraso_horas_uteis 0 e maior que 0 (como em promo-tarefas edge/testes/ponte.test.ts:125-150,237-250) e conferir que o consumidor não lê prazo nem hora atual.
- **Regra de negócio:** Atraso em horas úteis vem do evento; o consumidor nunca recalcula.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 63 (RT-03-07), 67 (RT-03-11)
- **Pronto quando:** Teste verde com os dois casos; mudar o relógio do banco não altera o valor creditado.
- **Itens do inventário:** I368, I261, I13, I255

### 84. Verificar de ponta a ponta e registrar a regra no documento do ecossistema  `RT-03-28`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Confirma no ambiente real que concluir uma tarefa atribuída num sistema dono credita a pessoa no Task Gifts, reabrir estorna e tarefa própria não pontua, sem nenhuma chamada à função antiga. Como o banco tem 0 tarefas, não há dado a migrar; só a regra a documentar.

- **De (Task Gifts):** nenhuma
- **Para:** homologação do Task Gifts + 1 sistema dono; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md
- **Como:** Roteiro com 4 tarefas de teste (regra, atribuída, própria, atrasada) num sistema com o destino Task_Gifts_V2 ativo, conferindo extrato, saldo e visão de contagem; atualizar o documento com valores aprovados, origem, estorno e o que foi descartado.
- **Regra de negócio:** A pessoa ganha ou perde pontos pela tarefa do jeito combinado, sem depender de clique no navegador.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 78 (RT-03-22), 80 (RT-03-24), 258 (RT-12-10), 266 (RT-12-18), 83 (RT-03-27), bloco RT-02
- **Pronto quando:** Roteiro executado com os 4 casos batendo; extrato soma igual ao saldo; documento do ecossistema atualizado com link para as migrations novas.
- **Itens do inventário:** I11, I12, I252


---

## Bloco RT-04 — Tabela de faixas de bônus e penalidade, débito por atraso e extrato com contestação (complementa C-03, C-05, C-07, C-12)

_Efeito no negócio: o dono decide quanto vale cada faixa de atraso numa tela com segunda aprovação, e o colaborador vê no extrato por que ganhou ou perdeu e pode contestar. Adaptar penalty_rules e as 6 faixas semeadas (atraso leve/moderado/grave 25/50/75%, retrabalho 50% e 100%, incompleta 100%, reincidência x1,5) para desconto por dia útil de atraso; teto de pontos por tarefa e teto diário (limites da missão e sugestão do xpBalancingService como calibragem). task_penalties vira linha de débito no extrato. Copiar a trava 'penalidade só pelo servidor e nunca negativa'. Penalidade manual vira ajuste auditado com 2º aprovador; apply_task_penalty e a chamada do navegador são descartados. Reaproveitar as telas PenaltyRulesManager e 'Penalidades recentes' como base da tela de faixas e do extrato, corrigindo as falhas de acessibilidade e de estado. Resumo do extrato (concluída = no prazo ou atrasada; recusada não conta) e estatística pessoal vindos do extrato. Descartar as RLS antigas de modelos, regras e penalidades._

### 85. Decidir com o dono o valor de cada faixa de atraso por dia útil  `RT-04-01`

**Tipo:** decidir · **Reaproveitamento:** adaptar · **Estado:** decisão pendente do dono

O dono recebe uma folha de proposta e escolhe quanto custa cada dia útil de atraso: dia 1 (vencido), dia 2 (atrasado), 3 a 9 (risco iminente), 10 a 14, 15 a 29 e 30 ou mais. As 6 faixas antigas (25/50/75%, retrabalho 50/100%, incompleta 100%) e os números do formulário de cargo entram só como ponto de partida. Sem essa decisão nenhum ponto é tirado de ninguém.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:318-326 (6 faixas semeadas) e :110-112 (x1,5); src/components/admin/PositionsManager.tsx:30-43 (TEMPLATE_FORM_PADRAO: +50 XP, +25 moedas, -25 atraso, -50 retrabalho)
- **Para:** adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md (registro de decisão da tabela de faixas, insumo da etapa 168 C-05)
- **Como:** Montar a proposta convertendo as faixas antigas em horas corridas (até 24 h, 24-48 h, mais de 48 h) para dias úteis, que é a medida que já chega pronta no campo dias_uteis_atraso do evento tarefa.atrasada (o Task Gifts nunca recalcula). Os nomes das 6 faixas (vencido, atrasado, risco iminente, +10, +15, +30 dias) vêm da régua de promo-tarefas/src/hooks/tasks/prazoUtil.ts:110-125. Atenção: essa régua conta dias de calendário, e o próprio código marca como NÃO VERIFICADO se deveria pular fim de semana. Então só os nomes e os cortes são reaproveitados, e o dono confirma que, para pontos, valem os dias úteis do evento. Levar duas opções: (A) percentual do valor da tarefa com teto acumulado de 100% (a antiga 'incompleta 100%' vira esse teto) ou (B) valor fixo por dia, crescente por faixa. Retrabalho fica registrado como 'aguarda RT-06' (não existe evento de devolução).
- **Regra de negócio:** Desconto só por atraso medido pelo sistema dono em dias úteis; tarefa própria não perde ponto; faixa 'incompleta' deixa de existir como penalidade única e vira o teto do desconto diário acumulado; retrabalho só pontua depois que existir devolução no promo-tarefas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00, 168 (C-05), 30 (A-30)
- **Pronto quando:** Documento de decisão assinado pelo dono com: opção A ou B, valor de cada uma das 6 faixas de dias úteis, e registro explícito de que retrabalho espera o RT-06.
- **Itens do inventário:** I9, I88, I101, I170, I246, I247, I248, I370

### 86. Decidir teto por tarefa, teto diário de desconto e janela de reincidência  `RT-04-02`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

O dono define três limites: o máximo que uma tarefa pode valer ou tirar, o máximo que uma pessoa pode perder num dia e por quantos dias um atraso anterior conta como reincidência. Isso evita que uma pessoa com muitas tarefas vencidas zere o saldo numa manhã e dá prazo claro ao 'x1,5'.

- **De (Task Gifts):** src/lib/validations.ts:125-160 (XP e moedas 0-50.000); src/test/validacaoQuestBuilderForm.test.ts:20-46; src/services/xpBalancingService.ts:75-160 (penaltyMultiplierSuggestion 1,25/0,9/1,0); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:110-112 (escalation_multiplier 1,5)
- **Para:** adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md (complementa etapa 170 C-07, que trata o teto de crédito)
- **Como:** Usar o limite de 50.000 da missão como teto absoluto técnico (nada passa disso nem por erro) e propor teto diário de débito por cargo. A sugestão de multiplicador do xpBalancingService entra como referência para calibrar, não como valor automático. Propor janela de 30 dias para reincidência.
- **Regra de negócio:** Nenhum lançamento de tarefa passa do teto absoluto; débito do dia acima do teto diário vira linha zero 'acima do teto'; reincidência multiplica por 1,5 só dentro da janela aprovada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 85 (RT-04-01), 170 (C-07)
- **Pronto quando:** Decisão registrada com os três números (teto por tarefa, teto diário por cargo, janela de reincidência em dias) e o multiplicador de reincidência confirmado ou trocado.
- **Itens do inventário:** I164, I198, I249, I344

### 87. Remover a penalidade manual morta e a leitura antiga de tarefas pontuadas  `RT-04-03`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Sai o caminho em que um gestor tirava XP e moedas de alguém direto do navegador. Nenhuma tela o usa e o banco já o recusa, mas ele continua no código como modelo errado. Removido, a única forma de perder ponto por tarefa passa a ser o atraso medido pelo sistema dono.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:161-199 (apply_task_penalty); src/services/positionsService.ts:281-304 (getTaskScores/getMyTaskScores) e :356-378 (applyPenalty); src/hooks/usePositions.ts:160-173 (useTaskScores/useMyTaskScores) e :204-227 (useApplyPenalty); src/test/positionsService.test.ts:243-270
- **Para:** task_gifts_v2: migration nova de remoção (drop function apply_task_penalty) e limpeza de positionsService.ts, usePositions.ts e positionsService.test.ts
- **Como:** Migration idempotente com drop function if exists public.apply_task_penalty(uuid,uuid,text,integer,integer,text,uuid); apagar applyPenalty, useApplyPenalty, getTaskScores, getMyTaskScores, useTaskScores, useMyTaskScores e os três testes que só simulam a RPC. A lista de tarefas fica no promo-tarefas (useMyWorkItems).
- **Regra de negócio:** Penalidade manual por pessoa não existe; ajuste só pelo fluxo auditado com 2º aprovador (RT-04-12).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-01
- **Pronto quando:** grep por apply_task_penalty, applyPenalty, useApplyPenalty, getTaskScores e useTaskScores em src/ e na última migration aplicada não acha uso; npm test e tsc passam; a função não existe mais no banco de teste.
- **Itens do inventário:** I10, I63, I94, I186

### 88. Dar sinal ao extrato para aceitar a linha de débito de atraso  `RT-04-04`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

O extrato único passa a registrar perdas, não só ganhos. Cada desconto por atraso vira uma linha com motivo, dia e tarefa, e o saldo da pessoa é sempre a soma do extrato. Sem isso o desconto teria que voltar para uma tabela paralela que ninguém audita.

- **De (Task Gifts):** supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-51 (economy_grants: amount >= 0, credit só xp/coins, UNIQUE user/kind/source_id/credit); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:83-94 (task_penalties: tipo, XP/moedas, motivo, quem aplicou)
- **Para:** task_gifts_v2/supabase/migrations/(nova)_extrato_debito_tarefa.sql (camada de pontos; complementa etapas 166 C-03 e 175 C-12)
- **Como:** Acrescentar ao extrato a coluna direcao ('credito'|'debito') mantendo amount >= 0, e campos de referência da tarefa (sistema_dono, tarefa_dono_id, titulo, motivo, dia). O kind do atraso usa source_id = 'tarefa:{id}:atraso:{AAAA-MM-DD}', a mesma chave do evento, para que repetir o evento não desconte duas vezes. O formato 'quem, quanto, por quê' vem de task_penalties. Se o RT-03 já tiver dado sinal ao extrato, esta etapa só acrescenta o kind e os campos do débito.
- **Regra de negócio:** Um desconto por tarefa por dia útil; valor sempre positivo com direção explícita; linha nunca é editada nem apagada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-02, bloco RT-03, 87 (RT-04-03)
- **Pronto quando:** Inserir duas vezes a mesma chave tarefa:{id}:atraso:{dia} gera uma linha só; inserir amount negativo cai no CHECK; saldo recalculado pela soma do extrato bate com o saldo do perfil.
- **Itens do inventário:** I8, I244

### 89. Copiar a trava 'débito só pelo servidor e nunca negativo' para o novo lançamento  `RT-04-05`

**Tipo:** portar_regra · **Reaproveitamento:** copiar · **Estado:** a fazer

Ninguém, pelo navegador, consegue se dar pontos com uma 'penalidade negativa' nem tirar pontos de um colega. A função que lança o débito de atraso nasce já fechada, do mesmo jeito que a trava que hoje protege a tabela antiga.

- **De (Task Gifts):** supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:9-27 (revoke de public/anon/authenticated, grant a service_role, CHECK task_penalties_valores_nao_negativos); supabase/migrations/20260711194518_21fe4b98-2203-4c4c-9e6e-473619271142.sql:9
- **Para:** task_gifts_v2/supabase/migrations/(nova)_extrato_debito_tarefa.sql (função de débito da camada de pontos)
- **Como:** A função de débito é SECURITY DEFINER com search_path fixo; revoke execute from public, anon, authenticated; grant só a service_role (chamada pelo processador da caixa de entrada). CHECK not valid + validate de valor >= 0 nas linhas de débito. O saldo não fica negativo, e a linha grava o valor efetivamente descontado, para não repetir o truncamento silencioso apontado em DQ-11.
- **Regra de negócio:** Penalidade de tarefa só o servidor aplica, e nunca com valor negativo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 88 (RT-04-04)
- **Pronto quando:** has_function_privilege('authenticated', função de débito, 'EXECUTE') = false e ('service_role') = true; débito negativo cai em check_violation sem mexer no saldo (provado em RT-04-18).
- **Itens do inventário:** I62, I263

### 90. Criar a tabela estruturada de faixas no lugar de penalty_rules  `RT-04-06`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A configuração de penalidade passa a ser uma tabela que o cálculo realmente lê, ao contrário da atual, que nada aplica (ECO-14). Cada linha diz 'de N a M dias úteis de atraso, desconta X', sem texto livre que ninguém avalia.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:96-117 (penalty_rules: tipo, trigger_condition em texto, % e fixo de XP/moedas, is_escalating, is_active); src/services/positionsService.ts:93-108 (tipo PenaltyRule) e :381-425
- **Para:** task_gifts_v2/supabase/migrations/(nova)_faixas_pontos_tarefa.sql (tabelas faixas_pontos_tarefa e faixas_pontos_versao; etapa 168 C-05)
- **Como:** Tabela de versões (rascunho, aguardando_aprovacao, vigente, substituida; editado_por, aprovado_por, vigente_desde) e tabela de faixas por versão (tipo: atraso, antecipacao, no_prazo, retrabalho; dias_uteis_min, dias_uteis_max; percentual; valor_fixo; reincidente_multiplicador; ativa). trigger_condition é descartado. Faixas de retrabalho existem mas ficam desligadas até o RT-06. Índice único impede duas versões vigentes. RLS: leitura para logados, escrita só por funções (sem FOR ALL).
- **Regra de negócio:** Faixas de atraso cobrem todos os dias úteis sem buraco (1, 2, 3-9, 10-14, 15-29, 30+); só uma versão vigente por vez.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 85 (RT-04-01), 86 (RT-04-02)
- **Pronto quando:** Constraint impede faixas sobrepostas ou com buraco na mesma versão; tentar gravar direto na tabela como authenticated é negado; não há coluna de condição em texto.
- **Itens do inventário:** I9, I100, I187, I245, I247

### 91. Exigir segundo aprovador para a tabela de faixas entrar em vigor  `RT-04-07`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Mudar quanto vale um dia de atraso exige duas pessoas: quem edita e um diretor diferente que aprova. Assim ninguém altera sozinho a régua que mexe no bolso de todos.

- **De (Task Gifts):** supabase/migrations/20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:520-625 (review_purchase: first_approver_id, 'exige um segundo aprovador distinto'); src/hooks/usePurchaseGovernance.ts:51-66
- **Para:** task_gifts_v2/supabase/migrations/(nova)_faixas_pontos_tarefa.sql (funções enviar_faixas_para_aprovacao e aprovar_faixas)
- **Como:** Adaptar a lógica de aprovação dupla do resgate da loja: a primeira ação grava editado_por e põe a versão em aguardando_aprovacao; a aprovação recusa se o aprovador for o mesmo que editou; aprovada, a versão anterior vira substituida e a nova vigente_desde = agora. Cada passo grava trilha (quem, quando, motivo). Lançamentos já feitos não são recalculados.
- **Regra de negócio:** Tabela de faixas só vale depois de aprovada por pessoa distinta de quem editou; mudança não é retroativa.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 90 (RT-04-06)
- **Pronto quando:** Quem editou tenta aprovar e recebe erro; um segundo diretor aprova e só então a versão fica vigente; débitos lançados antes da troca continuam com o valor antigo.
- **Itens do inventário:** I9, I245

### 92. Gravar a proposta inicial de faixas como rascunho a aprovar  `RT-04-08`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

A tabela já nasce preenchida com a proposta decidida em RT-04-01, mas como rascunho, sem efeito até o segundo aprovador. Isso corrige o que existe hoje: a semente antiga nem chegou à produção (0 linhas) e mostrava ao gestor regras que não valiam.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:318-326; src/components/admin/PositionsManager.tsx:30-43
- **Para:** task_gifts_v2/supabase/migrations/(nova)_faixas_pontos_tarefa_semente.sql
- **Como:** Insert idempotente de uma versão 'rascunho' com as 6 faixas de dias úteis e os valores aprovados pelo dono (ou, se a decisão ainda não saiu, os valores antigos convertidos e marcados 'proposta'). Valores do TEMPLATE_FORM_PADRAO servem só de valor-base de referência para a opção B. Nada é migrado de produção: penalty_rules e task_penalties têm 0 linhas.
- **Regra de negócio:** Semente nunca entra vigente; só vale depois do fluxo de RT-04-07.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 90 (RT-04-06), 91 (RT-04-07)
- **Pronto quando:** Após aplicar a migration há exatamente uma versão em rascunho com as faixas sem buraco e nenhuma vigente; rodar de novo não duplica.
- **Itens do inventário:** I88, I101, I170, I246, I370

### 93. Lançar o débito diário a partir de tarefa.atrasada  `RT-04-09`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Cada dia útil em que uma tarefa atribuída ou de regra continua vencida, o responsável perde o valor da faixa daquele dia, e isso aparece no extrato com o motivo 'atraso de N dias úteis'. Tarefa criada para si mesma gera linha zero 'tarefa própria não penaliza'.

- **De (Task Gifts):** nenhuma (o Task Gifts não tem job de tarefa vencida; a faixa 'incompleta' em supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:326 nunca foi aplicada)
- **Para:** task_gifts_v2: processador da caixa de entrada de pontos (RT-02) para o tipo tarefa.atrasada v1; lê promo-tarefas/contratos/eventos/tarefa.atrasada/v1.json
- **Como:** O processador lê o evento já validado pela caixa de entrada, ignora origem 'propria' ou ausente (linha zero) e tarefa sem dp_colaborador_id, busca a faixa vigente por dias_uteis_atraso, calcula sobre o valor-base da tarefa (RT-03/etapa 169) e chama a função de débito de RT-04-05 com a chave tarefa:{id}:atraso:{dia}. Nunca recalcula atraso (o dono já mediu em tarefas_varrer_atrasos, promo-tarefas sql/promo_tarefas_modelo.sql:698-811; origem em :550-561).
- **Regra de negócio:** Tarefa própria não gera penalidade; fim de semana e feriado não descontam (não há evento); concluir depois não devolve débito já lançado; o consumidor nunca recalcula o atraso.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2, todos os sistemas donos de tarefa
- **Depende de:** bloco RT-02, bloco RT-03, 89 (RT-04-05), 91 (RT-04-07), 166 (C-03)
- **Pronto quando:** Tarefa atribuída vencida há 3 dias úteis gera 3 linhas de débito em 3 dias com o valor das faixas 1, 2 e 3-9; tarefa própria gera 3 linhas zero; reprocessar o mesmo evento não duplica.
- **Itens do inventário:** I8, I175, I244, I248

### 94. Aplicar o multiplicador de reincidência no débito  `RT-04-10`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem deixa tarefas atrasarem com frequência perde mais por dia de atraso do que quem atrasou uma vez. O extrato mostra 'reincidência x1,5' na linha, para a pessoa entender por que o valor foi maior.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:110-112 (is_escalating, escalation_multiplier 1,5); src/services/positionsService.ts:93-108
- **Para:** task_gifts_v2: processador de tarefa.atrasada (RT-04-09) e coluna reincidente_multiplicador da faixa (RT-04-06)
- **Como:** Antes de lançar, contar no extrato quantas tarefas distintas do mesmo responsável tiveram débito de atraso dentro da janela decidida em RT-04-02; se acima do limite, multiplicar pelo fator da faixa, respeitando o teto de RT-04-11. O cálculo antigo nunca existiu; só a ideia é aproveitada.
- **Regra de negócio:** Reincidência = outra tarefa com atraso dentro da janela aprovada; multiplicador só nas faixas marcadas como escalonáveis.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 86 (RT-04-02), 93 (RT-04-09)
- **Pronto quando:** Pessoa com 2 tarefas atrasadas na janela recebe o débito x1,5 com o motivo visível; a mesma situação fora da janela recebe o valor simples.
- **Itens do inventário:** I100, I249

### 95. Aplicar o teto por tarefa e o teto diário de desconto  `RT-04-11`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Uma tarefa não consegue tirar mais do que o teto aprovado, e ninguém perde num dia mais do que o limite do cargo, mesmo com muitas tarefas vencidas juntas. O excedente fica no extrato como 'acima do teto', com valor zero.

- **De (Task Gifts):** src/lib/validations.ts:125-160 (XP e moedas máximos 50.000); src/test/validacaoQuestBuilderForm.test.ts:20-46
- **Para:** task_gifts_v2: função de débito (RT-04-05) e processador de tarefa.atrasada (complementa etapa 170 C-07, que limita o crédito)
- **Como:** No servidor: somar os débitos já lançados da tarefa e do dia antes de gravar; cortar no teto e gravar a diferença como linha zero com motivo. CHECK no banco com o teto absoluto (referência 50.000 da missão) para nenhum valor absurdo passar nem por erro de configuração.
- **Regra de negócio:** Débito acumulado por tarefa nunca passa do teto; débito por pessoa por dia nunca passa do teto do cargo; excedente vira linha zero explicada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 86 (RT-04-02), 93 (RT-04-09), 170 (C-07)
- **Pronto quando:** Simulação com 20 tarefas vencidas da mesma pessoa no mesmo dia: o total descontado para no teto diário e as demais linhas aparecem como 'acima do teto'; uma tarefa vencida há 40 dias úteis não passa do teto por tarefa.
- **Itens do inventário:** I198, I344

### 96. Criar o ajuste manual auditado com segundo aprovador  `RT-04-12`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quando um débito estiver errado, a correção é uma nova linha no extrato (crédito ou débito), com motivo, autor e aprovador diferentes. A linha original nunca é editada, e ninguém consegue tirar pontos de alguém sozinho.

- **De (Task Gifts):** src/services/positionsService.ts:356-378 (applyPenalty: motivo e quem aplicou); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:161-199; supabase/migrations/20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:520-625 (padrão de 2º aprovador)
- **Para:** task_gifts_v2/supabase/migrations/(nova)_ajuste_pontos_tarefa.sql (funções propor_ajuste e aprovar_ajuste; etapa 175 C-12)
- **Como:** propor_ajuste grava pedido com linha_original_id, valor, direção e motivo obrigatório; aprovar_ajuste recusa se o aprovador for o autor ou o próprio beneficiado e só então chama a função de lançamento (service_role). Ajuste não pode ser débito em tarefa de origem própria. A ideia 'motivo e quem aplicou' vem de applyPenalty; o resto é novo.
- **Regra de negócio:** Todo ajuste tem autor, aprovador distinto e motivo; linha original imutável; não há desconto manual fora deste fluxo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 88 (RT-04-04), 89 (RT-04-05)
- **Pronto quando:** Autor tenta aprovar o próprio ajuste e recebe erro; após aprovação de outra pessoa aparece nova linha de ajuste ligada à original, que continua igual.
- **Itens do inventário:** I99, I262

### 97. Ligar a contestação de uma linha do extrato à revisão do chefe  `RT-04-13`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O colaborador que discorda de um desconto clica em 'Contestar', escreve o motivo, e o chefe imediato recebe a revisão com prazo. A decisão do chefe vira um ajuste auditado, aprovado também pelo RH. Fim da reclamação informal.

- **De (Task Gifts):** nenhuma
- **Para:** task_gifts_v2: tabela contestacoes_pontos (só o pedido ligado à linha do extrato) e função contestar_linha. A tarefa de revisão para o chefe nasce no promo-tarefas, no quadro 'Contestações de pontos' da etapa 175 C-12, e não numa tabela de tarefas do Task Gifts.
- **Como:** contestar_linha confere que a linha é do próprio usuário e que ainda não tem contestação aberta, grava o pedido e pede a criação da tarefa de revisão no promo-tarefas, usando a regra da etapa 175: responsável é o chefe imediato, ou o coordenador de RH se o chefe criou ou prorrogou a tarefa; prazo e escalonamento seguem a etapa 175 e a A-30. O Task Gifts só escuta o tarefa.concluida dessa tarefa de revisão. Decisão 'procede' chama propor_ajuste (RT-04-12) com o chefe como autor, e o RH ou a direção aprovam. Decisão 'não procede' fecha o pedido sem lançamento, com o motivo visível no extrato. O quadro, a regra e o prazo não são criados aqui: são da etapa 175. Esta etapa só faz a ligação entre o pedido, a tarefa de revisão e o ajuste auditado.
- **Regra de negócio:** Uma contestação aberta por linha; quem decide não pode ser quem gerou a situação contestada; resultado sempre como nova linha ou como recusa motivada.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** 96 (RT-04-12), 175 (C-12), 30 (A-30)
- **Pronto quando:** Contestar uma linha cria o cartão para o chefe; aprovar 'procede' gera linha de ajuste após 2º aprovador; contestar a mesma linha de novo enquanto aberta é recusado.

### 98. Reaproveitar a tela de regras como tela de faixas com aprovação dupla  `RT-04-14`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

O dono vê numa tela só a tabela vigente, o rascunho em edição e quem precisa aprovar. Editar e aprovar são botões diferentes, e o segundo só aparece para outra pessoa. A tela antiga, que deixava o admin editar regras sem efeito, sai.

- **De (Task Gifts):** src/components/admin/PenaltyRulesManager.tsx:20-347 (agrupamento por tipo, switch de ativar; defeitos em :21 isLoading ignorado, :220-243 e :287-290 chaves sem rótulo, :281-284 resumo só com %); src/pages/AdminPanel.tsx:58,141,265
- **Para:** task_gifts_v2/src/components/admin/pontos/FaixasPontosTarefa.tsx (nova; substitui a aba 'penalties' do AdminPanel)
- **Como:** Manter o layout por tipo e o switch de ativar; trocar 'condição em texto' por campos de dias úteis mín/máx; mostrar % e valor fixo juntos no resumo; botões Enviar para aprovação e Aprovar chamando as funções de RT-04-07. Corrigir os defeitos: estado de carregando e de vazio, aria-label em cada switch, resumo completo. Os defeitos antigos ficam registrados como padrão a não copiar.
- **Regra de negócio:** Tela só existe junto com o cálculo que a usa; aprovação só por pessoa distinta.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 91 (RT-04-07), 92 (RT-04-08)
- **Pronto quando:** Teste de tela: carregando e vazio aparecem; cada switch tem nome para leitor de tela; quem editou não vê o botão Aprovar; aba 'penalties' antiga não monta mais PenaltyRulesManager.
- **Itens do inventário:** I100, I102, I175, I176, I280

### 99. Transformar 'Penalidades recentes' no extrato de pontos por tarefa  `RT-04-15`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cada pessoa vê linha a linha por que ganhou ou perdeu pontos: data, sistema, título da tarefa, origem, motivo (no prazo, atraso de N dias, reincidência, acima do teto, própria não pontua, ajuste) e valor com sinal. Cada linha tem 'Abrir no sistema' e 'Contestar'.

- **De (Task Gifts):** src/components/admin/PenaltyRulesManager.tsx:303-344 (tabela data, tipo, XP deduzido, motivo); src/services/positionsService.ts:80-91 (tipo TaskPenalty) e :341-354 (getTaskPenalties); src/hooks/usePositions.ts:197-202
- **Para:** task_gifts_v2/src/components/pontos/ExtratoPontosTarefa.tsx (nova; tela de extrato da etapa 175 C-12, também servida ao Zapp 'Minhas tarefas')
- **Como:** Partir da tabela de penalidades recentes e do formato 'quem, quanto, por quê' de getTaskPenalties, mas ler o extrato único (RT-04-04) filtrado pelo usuário da sessão, nunca task_penalties. Acrescentar colunas sistema_dono, titulo, origem e o link do sistema dono; botão Contestar chama RT-04-13.
- **Regra de negócio:** Pessoa vê só o próprio extrato (gestor vê o do time pela RLS do extrato); linha original nunca muda, ajuste aparece como linha nova ligada.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** 93 (RT-04-09), 97 (RT-04-13)
- **Pronto quando:** Toda linha mostra sistema, origem, motivo, valor com sinal e link que abre a tarefa no sistema dono; usuário A não vê linhas de B; contestar abre a revisão.
- **Itens do inventário:** I8, I98, I177, I244

### 100. Montar o resumo do extrato e a estatística pessoal a partir das linhas  `RT-04-16`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

No topo do extrato e na tela de estatísticas a pessoa vê quantas tarefas pontuadas concluiu, quantas no prazo, quantas atrasadas e quanto ganhou e perdeu no período. Os números batem com as linhas porque saem delas.

- **De (Task Gifts):** src/services/positionsService.ts:427-458 (getUserTaskStats: concluída = on_time + late; recusada não conta); src/hooks/usePositions.ts:268-274; src/pages/PersonalStats.tsx:63-76 (resumo de missões por dificuldade e XP de missões)
- **Para:** task_gifts_v2/src/components/pontos/ResumoExtratoTarefa.tsx e view/função resumo_extrato_tarefa (cabeçalho do extrato, etapa 175; painéis E-01 etapa 192)
- **Como:** Portar a regra de contagem (concluída = no prazo ou atrasada; recusada ou cancelada não conta) para uma função que lê o extrato e os eventos recebidos (tarefa.concluida, tarefa.cancelada, tarefa.atrasada), nunca task_scores. Somar pontos ganhos, perdidos e ajustes. 'Pendentes' sai do resumo de pontos: o Task Gifts não recebe evento de tarefa aberta e dentro do prazo, então só consegue mostrar as 'abertas em atraso' (tarefas com tarefa.atrasada e sem conclusão). A contagem completa de abertas e pendentes continua nos indicadores do promo-tarefas (workItemAggregates/TasksKpiStrip). Usar o resumo de missões do PersonalStats como modelo visual.
- **Regra de negócio:** Concluída = no prazo ou atrasada; recusada ou cancelada não conta; ganhos e perdas do resumo são a soma exata das linhas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 99 (RT-04-15)
- **Pronto quando:** Teste com 5 eventos (2 concluídas no prazo, 1 concluída com atraso, 1 cancelada, 1 tarefa.atrasada de tarefa ainda aberta) mostra: concluídas 3, no prazo 2, atrasadas 1, abertas em atraso 1, cancelada fora da contagem. Ganhos menos perdas é igual à soma das linhas do extrato no período.
- **Itens do inventário:** I103, I188, I209, I274

### 101. Mostrar a sugestão de calibragem ao lado da tabela de faixas  `RT-04-17`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Ao revisar as faixas, o dono vê se os pontos de tarefa estão inflando ou murchando a economia e qual ajuste o sistema sugere. É só uma sugestão: mudar a tabela continua exigindo edição e segundo aprovador.

- **De (Task Gifts):** src/services/xpBalancingService.ts:16-160 (computeGini, recommendBalancing, penaltyMultiplierSuggestion); src/components/admin/economia/SaudeDaEconomia.tsx
- **Para:** task_gifts_v2/src/components/admin/pontos/FaixasPontosTarefa.tsx (painel 'Saúde dos pontos de tarefa')
- **Como:** Chamar recommendBalancing com a distribuição de pontos vindos de tarefa (créditos e débitos do extrato do período) e exibir o multiplicador sugerido de penalidade com a explicação. Botão 'Usar sugestão no rascunho' só preenche o rascunho, nunca a versão vigente.
- **Regra de negócio:** Sugestão automática nunca altera a tabela vigente.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 98 (RT-04-14), 93 (RT-04-09)
- **Pronto quando:** Painel mostra o índice de desigualdade e o multiplicador sugerido; usar a sugestão cria ou altera só o rascunho, que ainda exige 2º aprovador.
- **Itens do inventário:** I164

### 102. Adaptar o teste de banco das forjas para o débito de atraso  `RT-04-18`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Um teste em Postgres de verdade prova que o desconto de atraso não pode ser usado para fraude: o app não chama a função, valor negativo não vira crédito, ninguém desconta de colega, e mudar a tabela sem segundo aprovador não funciona.

- **De (Task Gifts):** scripts/db-tests/forjas-criticas.sql:8,25-35,76-111; scripts/db-tests/esquema-forjas-criticas.sql:29-53
- **Para:** task_gifts_v2/scripts/db-tests/pontos-tarefa-debito.sql (+ esquema mínimo); complementa RT-12
- **Como:** Repetir os três casos do teste atual trocando apply_task_penalty pela função de débito: authenticated sem EXECUTE e service_role com; débito -5000 cai em check_violation sem mudar saldo; usuário A não desconta de B (insufficient_privilege). Acrescentar: mesma chave tarefa:{id}:atraso:{dia} duas vezes gera uma linha; origem 'propria' gera zero; aprovar a própria edição de faixas falha; teto diário respeitado.
- **Regra de negócio:** Débito só pelo servidor, nunca negativo, sem penalizar colega, idempotente por dia, com 2º aprovador na tabela.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 89 (RT-04-05), 91 (RT-04-07), 93 (RT-04-09), 95 (RT-04-11), bloco RT-12
- **Pronto quando:** O script roda no Postgres descartável do CI com ON_ERROR_STOP e imprime 'ok' para os 7 casos; falha se qualquer trava for removida.
- **Itens do inventário:** I64, I318, I358

### 103. Descartar as RLS antigas e as tabelas de regras e penalidades  `RT-04-19`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Saem as permissões que deixavam gestor gravar, alterar ou apagar penalidade direto na tabela e admin editar regras sem efeito, junto com as tabelas antigas. Fica só o caminho novo: faixa aprovada, débito pelo servidor e extrato.

- **De (Task Gifts):** supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1161-1162 (penalty_rules), :1169-1170 (position_task_templates), :1276-1278 (task_penalties FOR ALL de gestor); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:83-117 e :158; src/services/positionsService.ts:341-354,381-425; src/hooks/usePositions.ts:197-202,229-266
- **Para:** task_gifts_v2: migration nova de remoção (drop policies, drop table task_penalties e penalty_rules, drop trigger) e limpeza de positionsService.ts e usePositions.ts
- **Como:** Depois de RT-04-14 e RT-04-15 no ar: drop das policies listadas, do trigger update_penalty_rules_updated_at e das tabelas penalty_rules e task_penalties (0 linhas em produção, nada a migrar); remover getTaskPenalties, getPenaltyRules, updatePenaltyRule, createPenaltyRule e hooks. A policy de position_task_templates sai junto com o RT-05.
- **Regra de negócio:** Nenhum perfil grava em tabela de penalidade ou de regra direto; escrita só por função do servidor.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 98 (RT-04-14), 99 (RT-04-15), bloco RT-05
- **Pronto quando:** pg_policies não lista policy de penalty_rules, task_penalties nem position_task_templates; as tabelas não existem; grep pelos serviços antigos em src/ não acha nada; build e testes passam.
- **Itens do inventário:** I8, I9, I187, I244, I245, I265

### 104. Verificar ponta a ponta e registrar o fechamento de ECO-14 na documentação  `RT-04-20`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Confirma com um caso real em homologação que a régua inteira funciona: o dono aprova a tabela, a tarefa atrasa, a pessoa vê o desconto, contesta e recebe o ajuste. Depois a documentação passa a dizer que penalty_rules foi substituída e que a penalidade tem efeito.

- **De (Task Gifts):** nenhuma
- **Para:** adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md e relatório de banco do Task Gifts (ECO-14, B06)
- **Como:** Em homologação com um sistema dono ativo: aprovar a tabela com dois diretores; criar tarefa atribuída com prazo vencido; rodar tarefas_varrer_atrasos em 3 dias úteis; conferir 3 linhas no extrato e o resumo; criar tarefa própria vencida e conferir linha zero; contestar uma linha e conferir o ajuste. Atualizar a doc com as decisões de RT-04-01/02 e marcar ECO-14 como resolvido.
- **Regra de negócio:** Penalidade só por atraso medido pelo dono, nunca em tarefa própria, com tabela aprovada por duas pessoas e extrato contestável.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2, todos os sistemas donos de tarefa
- **Depende de:** 97 (RT-04-13), 100 (RT-04-16), 101 (RT-04-17), 102 (RT-04-18), 103 (RT-04-19), bloco RT-13
- **Pronto quando:** Roteiro executado com evidência (prints ou consulta) dos 6 passos; Task_Gifts_V2.md atualizado com a tabela vigente e ECO-14 marcado resolvido.
- **Itens do inventário:** I175, I246


---

## Bloco RT-05 — Modelos de tarefa por cargo viram regras recorrentes no sistema dono, via promo-tarefas (complementa A-32, A-33, etapa 171 C-08)

_Efeito no negócio: a rotina de cada cargo passa a nascer sozinha no sistema do time, no dia certo, com prazo em horas úteis. Levar position_task_templates para o motor SQL do promo-tarefas como regra de agenda por cargo + recorrência: frequência vira recorrência, prazo em horas vira sla_horas_uteis, prioridade 'critical' vira 'urgent', duração estimada fica no modelo; XP e penalidades vão para a tabela de pesos do Task Gifts (RT-03/RT-04). Reaproveitar mission_period (dia/semana/mês no fuso de São Paulo) como gerador de período e a chave única de user_mission_progress como chave da ocorrência. Confirmação ao excluir regra mostrando quantas tarefas abertas dependem dela. Cargo e vínculo pessoa-cargo vêm do Departamento Pessoal V3 via promo-acessos (etapa 8 A-08, troca de cargo etapa 36): descartar positions, user_positions, get_user_department_id, cadastro de cargo, TaskTemplateFormDialog morto, serviços/hooks de modelo e os testes de tela de cargo._

### 105. Decidir como a prioridade 'crítica' do modelo vira prioridade do promo-tarefas  `RT-05-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

O dono escolhe se a 'Crítica' do Task Gifts vira 'Urgente' no promo-tarefas ou se a lista muda (matriz de Eisenhower da pendência A187). Sem essa decisão a rotina de um cargo pode nascer com a urgência errada no quadro do time.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:157-162 (cores) e 316-325 (lista Baixa/Média/Alta/Crítica); supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:23 (priority texto livre, sem CHECK)
- **Para:** doc do ecossistema (registro de decisões, A187) + promo-tarefas sql/promo_tarefas_modelo.sql:340 (CHECK low/medium/high/urgent)
- **Como:** Levar ao dono as três listas existentes (Task Gifts low/medium/high/critical, promo-tarefas low/medium/high/urgent em workItem.types.ts:9, desenho Eisenhower) com a proposta critical→urgent e registrar a escolha; até lá vale o mapa provisório da etapa 171 (C-08).
- **Regra de negócio:** Prioridade do modelo por cargo: low→low, medium→medium, high→high, critical→urgent (provisório até decisão do dono).
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3
- **Depende de:** bloco RT-00
- **Pronto quando:** Decisão registrada no documento de decisões com data; o CHECK de prioridade do promo-tarefas e o de-para da RT-05-04 usam a lista escolhida.
- **Itens do inventário:** I85, I171

### 106. Decidir o prazo em horas úteis por frequência e o destino da duração estimada  `RT-05-02`

**Tipo:** decidir · **Reaproveitamento:** adaptar · **Estado:** decisão pendente do dono

O prazo do modelo é '24 horas corridas', o que faz a rotina de sexta vencer no sábado. O dono confirma a régua proposta: diária vence no fim do expediente do dia (10 h úteis), semanal em 40 h úteis (sexta 18:00, como na etapa 171), mensal conforme a ficha do cargo; e confirma que a duração estimada fica no modelo só como informação (não vira prazo nem ponto).

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:22-31 (frequency, expected_duration_minutes 60, deadline_hours 24 corridas); src/components/admin/PositionsManager.tsx:32-42 (padrões do formulário) e 328-335
- **Para:** doc do ecossistema (decisões) + promo-tarefas sql (sla_horas_uteis da série, A-32)
- **Como:** Apresentar a proposta com exemplos de calendário usando tarefas_prazo_horas_uteis (sql:179) e registrar; a duração estimada passa a ser um campo informativo do modelo/série (RT-05-07).
- **Regra de negócio:** Prazo da rotina é sempre em horas úteis (08:00-18:00, seg-sex, sem feriado, fuso de São Paulo); duração estimada é estimativa de esforço, não prazo.
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3
- **Depende de:** bloco RT-00
- **Pronto quando:** Tabela frequência→sla_horas_uteis aprovada pelo dono e citada no de-para da RT-05-04; decisão sobre duração estimada registrada.
- **Itens do inventário:** I85, I171, I369, I3

### 107. Apagar o diálogo morto de modelo de tarefa do Task Gifts  `RT-05-03`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Remove um formulário duplicado que nunca aparece na tela; o formulário real está dentro do PositionsManager (linhas 280-359). Menos código para manter e nenhuma tentação de copiá-lo para o promo-tarefas.

- **De (Task Gifts):** src/components/positions/TaskTemplateFormDialog.tsx:1-82; import sem uso em src/components/admin/PositionsManager.tsx:21; mocks em src/test/acaoDestrutivaConfirma.test.tsx:27 e src/test/cargoDialogoTela.test.tsx:23
- **Para:** Task Gifts V2 (remoção de código)
- **Como:** Excluir o arquivo, a linha de import e as duas linhas de vi.mock dos testes; rodar a suíte. Pode ser feito já, sem esperar o resto do bloco.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** bloco RT-01
- **Pronto quando:** grep por 'TaskTemplateFormDialog' em src não retorna nada; build e testes do Task Gifts passam.
- **Itens do inventário:** I90, I172, I279

### 108. Registrar o de-para campo a campo do modelo por cargo  `RT-05-04`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Deixa escrito, para quem for construir, para onde vai cada campo: título/descrição/checklist/frequência/prazo/prioridade/duração vão para a série recorrente do promo-tarefas; XP, moedas, desconto por atraso e por retrabalho vão para a tabela de pesos do Task Gifts; cargo vem do DP V3. Evita que a recompensa volte a viajar dentro da tarefa (DD-88).

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35; src/services/positionsService.ts:24-42; supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-293 (como o modelo pagava)
- **Para:** doc do ecossistema (capítulo de tarefas/colaboradores) + README do promo-tarefas (seção recorrência)
- **Como:** Tabela de 15 linhas (coluna antiga → destino → regra de conversão), usando as decisões RT-05-01 e RT-05-02, com referência às etapas 32 (A-32), 33 (A-33), 169 (C-06) e 171 (C-08).
- **Regra de negócio:** A tarefa não carrega pontos; o Task Gifts calcula faixa × peso do tipo × cargo ao ler tarefa.concluida.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts
- **Depende de:** 105 (RT-05-01), 106 (RT-05-02)
- **Pronto quando:** Documento publicado com todas as colunas de position_task_templates mapeadas, nenhuma coluna de ponto apontando para o promo-tarefas.
- **Itens do inventário:** I3, I250, I169, I278, I369, I85

### 109. Guardar o cargo do colaborador na cópia local de acesso do promo-tarefas  `RT-05-05`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Para a rotina 'nascer para quem ocupa o cargo', o promo-tarefas precisa saber o cargo de cada pessoa. Hoje acesso_usuario só tem departamento e chefe; o contrato colaborador.* do DP V3 já traz cargo_id e cargo. Assim o cargo tem uma fonte só e o Task Gifts não precisa de cadastro paralelo.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:5-15,37-47 (positions/user_positions, ideia substituída)
- **Para:** promo-tarefas sql/promo_tarefas_modelo.sql:24-33 (acesso_usuario) + tarefas_processar_evento (sql:894) para colaborador.criado/atualizado
- **Como:** Acrescentar cargo_id (cargos.id do DP V3) e cargo (texto), com índice, em acesso_usuario, e gravar os dois a partir de colaborador.criado/atualizado v1 (payload cargo_id/cargo, contrato v1.json:135-145) dentro da alimentação que a etapa 8 (A-08) liga. Combinar as colunas com o promo-acessos: o comentário de sql:20-23 diz que ele será o dono desta tabela, com o mesmo nome e as mesmas colunas, então a coluna nasce igual nos dois. Quando falta cargo_id, o campo fica nulo e a rotina vai para a fila.
- **Regra de negócio:** Cargo e vínculo pessoa-cargo têm um único dono: o Departamento Pessoal V3.
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3
- **Depende de:** A-08 (etapa 8)
- **Pronto quando:** Evento colaborador.atualizado com cargo_id novo muda acesso_usuario.cargo_id do colaborador; consulta por cargo_id lista os ocupantes ativos e não vencidos.
- **Itens do inventário:** I91, I2, I4, I251

### 110. Criar no banco o cálculo do período da rotina no fuso de São Paulo  `RT-05-06`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Dá ao gerador de A-32 uma régua única para saber 'qual é o dia, a semana (começando segunda) e o mês de hoje' no horário de Brasília, e qual o primeiro dia útil desse período. Evita rotina gerada no dia errado por causa do fuso.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:553-569 (mission_period)
- **Para:** promo-tarefas sql/promo_tarefas_modelo.sql (função tarefas_periodo junto de tarefas_eh_dia_util, sql:160-169)
- **Como:** Adaptar mission_period para tarefas_periodo(cadencia, p_agora) retornando inicio, fim e primeiro_dia_util (pulando fim de semana e feriado com tarefas_eh_dia_util); aceitar só daily/weekly/monthly, mesmo vocabulário de recorrencia.ts:13.
- **Regra de negócio:** Semana começa na segunda; rotina mensal nasce no 1º dia útil do mês; diária só em dia útil.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** A-32 (etapa 32), 106 (RT-05-02)
- **Pronto quando:** tarefas_periodo('weekly', '2026-12-13 23:30-03') (um domingo) devolve a semana de 07/12/2026 a 13/12/2026. Com 01/01 cadastrado como feriado no espelho, tarefas_periodo('monthly', '2026-01-15 10:00-03') devolve primeiro_dia_util = 02/01/2026 (sexta) e tarefas_periodo('monthly', '2027-01-15 10:00-03') devolve 04/01/2027, porque 02/01/2027 cai num sábado.
- **Itens do inventário:** I35

### 111. Acrescentar à série recorrente os campos que vêm do modelo por cargo  `RT-05-07`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A série criada em A-32 passa a aceitar 'para quem ocupa o cargo X' e a carregar o que o modelo já tinha pensado: título, descrição, checklist, prioridade, prazo em horas úteis, duração estimada e tipo da tarefa. Não ganha nenhum campo de ponto.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35; src/services/positionsService.ts:24-42
- **Para:** promo-tarefas sql (tarefa_recorrencias criada na etapa 32 A-32; tarefa_modelos da etapa 33 A-33)
- **Como:** Colunas alvo jsonb {tipo:'cargo', cargo_id} além de papel/pessoa, prioridade com o CHECK de sql:340, sla_horas_uteis, duracao_estimada_min (informativo), checklist_modelo, tipo e modelo_id opcional (tarefa_modelos); frequência usa o mesmo CHECK daily/weekly/monthly.
- **Regra de negócio:** Frequência vira recorrência, prazo vira sla_horas_uteis, 'critical' vira 'urgent', duração fica no modelo; XP e penalidades não entram.
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3
- **Depende de:** A-32 (etapa 32), A-33 (etapa 33), 108 (RT-05-04), 109 (RT-05-05)
- **Pronto quando:** Inserir série com alvo cargo, prioridade 'critical' é recusada pelo CHECK; colunas xp/moedas não existem no esquema; script reaplicável sem erro.
- **Itens do inventário:** I3, I250, I85, I171

### 112. Gravar a chave da ocorrência por série, pessoa e início do período  `RT-05-08`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** parcial

Garante que cada pessoa do cargo recebe uma e só uma tarefa por dia/semana/mês, mesmo se o gerador rodar duas vezes ou atrasar. É o mesmo padrão que o Task Gifts usa para progresso de missão por período.

- **De (Task Gifts):** supabase/migrations/20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:23-34 (UNIQUE user_id, mission_id, period_start)
- **Para:** promo-tarefas sql (tarefas.chave_idempotencia, índice único sql:406-407) + src/hooks/tasks/recorrencia.ts:51-53 (chaveDaOcorrencia)
- **Como:** Chave recorrencia:{serie}:{colaborador}:{inicio_do_periodo} gravada pela função geradora (a policy de criar exige chave nula, sql:1153-1156) e inserção com on conflict do nothing; atualizar chaveDaOcorrencia para aceitar o colaborador sem quebrar o formato antigo.
- **Regra de negócio:** Uma ocorrência por série × pessoa × período; refazer não duplica.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 110 (RT-05-06), 111 (RT-05-07)
- **Pronto quando:** Rodar o gerador 3 vezes no mesmo dia cria 1 tarefa por ocupante; teste de recorrencia.test.ts cobre a chave com colaborador.
- **Itens do inventário:** I34, I327

### 113. Fazer o gerador criar a rotina para cada ocupante ativo do cargo  `RT-05-09`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Efeito principal do bloco: no dia certo, a rotina do cargo aparece sozinha no quadro do time para cada pessoa que ocupa o cargo, com prazo em horas úteis e checklist zerado. Cargo vago não deixa a rotina sumir: ela cai na fila do time e o coordenador é avisado.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-47 (modelo ligado ao cargo e ao vínculo; nenhum gerador existe)
- **Para:** promo-tarefas sql (gerador do vigia da etapa 32 A-32, agendado no pg_cron como tarefas_varrer_atrasos em sql:801-810)
- **Como:** Na varredura de A-32, série com alvo cargo lê acesso_usuario (ativo, não vencido, cargo_id) e insere uma tarefa por ocupante com prazo = tarefas_prazo_horas_uteis(primeiro_dia_util 08:00, sla) e chave da RT-05-08; sem ocupante, uma tarefa na fila do time e outra 'Cargo {cargo} sem ocupante' ao coordenador (A-08).
- **Regra de negócio:** Rotina do cargo vai para quem ocupa o cargo hoje; cargo vago vai para a fila do time.
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3, Zapp
- **Depende de:** 112 (RT-05-08), A-32 (etapa 32), A-08 (etapa 8)
- **Pronto quando:** Série semanal de um cargo com 2 ocupantes gera 2 tarefas na segunda (ou no próximo dia útil se feriado), prazo sexta 18:00; cargo sem ocupante gera 1 tarefa na fila e o aviso ao coordenador.
- **Itens do inventário:** I3, I169, I250

### 114. Garantir que rotina criada para si mesma não pontue e que o prazo só mude pelo chefe  `RT-05-10`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** parcial

Mantém as regras já aprovadas pelo dono dentro da recorrência: série montada pelo coordenador gera tarefa de origem 'regra' (pontua); série que a própria pessoa cria para si gera 'própria' (sem ponto nem penalidade). Como quem 'criou' a ocorrência é o robô, só o chefe do responsável pode mudar o prazo.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-293 (pagamento fixo por modelo, que deixa de existir)
- **Para:** promo-tarefas sql (tarefas_origem, sql:550-561, e trava de prazo da 0.15.1)
- **Como:** O gerador grava serie_id em toda tarefa que cria. No campo criado_por_id, grava nulo quando a série é de cargo ou de papel (montada pelo coordenador) e grava o próprio colaborador quando a série é pessoal (criador = alvo). Com isso, tarefas_origem (sql:550-561) já devolve 'regra' no primeiro caso e 'propria' no segundo, sem mudar a assinatura nem tirar o immutable que a ponte (sql:594) e a varredura (sql:782) usam. A trava de prazo já trata criador nulo como 'só o chefe do responsável' (tarefas_pode_mudar_prazo, sql:103-122, 0.15.1): falta só o teste com uma ocorrência gerada.
- **Regra de negócio:** Tarefa criada para si mesma não gera ponto nem penalidade; prazo só muda por quem criou ou pelo chefe do responsável.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts
- **Depende de:** 113 (RT-05-09)
- **Pronto quando:** Ocorrência de série criada pelo coordenador publica tarefa.concluida com origem 'regra'; de série pessoal, origem 'propria'; o responsável recebe recusa ao mudar o prazo e o chefe consegue.
- **Itens do inventário:** I369

### 115. Levar o tipo da rotina no evento de tarefa para o Task Gifts pesar  `RT-05-11`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** parcial

Em vez de a tarefa dizer quanto vale, ela diz o que é ('rotina_cargo:conferencia_diaria'). O Task Gifts usa esse tipo e o cargo da pessoa para achar o valor na tabela de pesos. Troca o vínculo direto modelo→ponto pelo contrato.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:52-55 (task_scores.task_template_id: o ponto ligado ao modelo)
- **Para:** promo-tarefas contratos/eventos/tarefa.concluida/v2.json e tarefa.cancelada/v2.json (campo tipo) + tarefas_publicar_ponte (sql:563)
- **Como:** A série grava tipo na tarefa gerada (convenção rotina_cargo:{slug}); conferir que o payload já publicado com tipo (README 0.15.0) leva o valor da série; documentar a convenção no contrato sem criar versão nova.
- **Regra de negócio:** Quem pontua decide pelo tipo; a recompensa não viaja dentro da tarefa (DD-88).
- **Sistemas beneficiados:** promo-tarefas, Task Gifts
- **Depende de:** 113 (RT-05-09), bloco RT-02
- **Pronto quando:** Concluir uma ocorrência publica tarefa.concluida v2 com tipo 'rotina_cargo:...' validado pelo esquema do contrato; teste de ponte (edge/testes/ponte.test.ts) cobre o caso.
- **Itens do inventário:** I85

### 116. Ensaiar os casos especiais de pontos antes de ligar em produção  `RT-05-12`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de ligar, prova com números que férias não descontam, troca de responsável divide o atraso certo, prorrogação segue a regra, estorno tardio não mexe na liga fechada e quem entra depois recebe o que fez.

- **De (Task Gifts):** nenhuma (ensaio novo; usa scripts/db-tests como formato)
- **Para:** promo-tarefas testar-banco.sh e banco descartável do Task Gifts
- **Como:** Acrescentar ao roteiro da RT-13-15 seis cenários com o resultado esperado em pontos e rodá-los ponta a ponta, do evento ao extrato.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** RT-04-21, RT-03-30, RT-04-23, RT-03-31, RT-02-21, 287 (RT-13-15)
- **Pronto quando:** Os seis cenários batem com o esperado e o resultado está anotado no documento do ecossistema.
- **Itens do inventário:** NOVO-18

### 117. Criar a contagem de tarefas abertas que dependem de uma série e a desativação segura  `RT-05-13`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Antes de alguém apagar ou desligar uma rotina, o sistema sabe dizer quantas tarefas abertas nasceram dela e quem são os responsáveis. Série com tarefa aberta não é apagada, só desativada, para não deixar tarefa órfã.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:436-454 (conta ocupantes antes de excluir cargo) e 455-470 (aviso ao excluir modelo)
- **Para:** promo-tarefas sql (função tarefas_recorrencia_dependentes e desativar série)
- **Como:** Função security definer que conta tarefas não concluídas/canceladas por serie_id (por status e responsável) e rotina de desativar (ativa=false, para de gerar); exclusão física só sem dependentes, via policy do coordenador da A-12.
- **Regra de negócio:** Ninguém apaga, sem saber o impacto, algo de que outras tarefas dependem; com tarefa aberta, desativar em vez de excluir.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 113 (RT-05-09), A-12 (etapa 12)
- **Pronto quando:** Série com 3 tarefas abertas retorna 3 na contagem e recusa exclusão; desativada, não gera a próxima ocorrência e as 3 seguem abertas.
- **Itens do inventário:** I173, I333

### 118. Montar a tela 'Rotinas do cargo' na configuração do promo-tarefas  `RT-05-14`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

O coordenador de cada time cadastra a rotina do cargo no próprio sistema: título, cargo (lista vinda do DP V3), frequência, prioridade, prazo em horas úteis, duração estimada e checklist, vendo a próxima data em que nasce. Substitui a aba do Task Gifts, agora com checklist e horas úteis.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:268-408 (sub-aba Tarefas: formulário 285-351 e lista 370-404); src/pages/AdminPanel.tsx:264
- **Para:** promo-tarefas front (tela de configuração da etapa 12 A-12 e modelos da etapa 33 A-33; src/components/tasks/)
- **Como:** Reaproveitar só a lista de campos do formulário antigo, sem XP/moedas; listas fechadas como no resto da A-12, rótulos de RECURRENCE_LABELS (recorrencia.ts:15-19) e prévia do prazo com prazoDoSla (prazoUtil.ts:39); ação liberada pelo papel coordenador.
- **Regra de negócio:** Rotina do cargo é configurada pelo coordenador do time dono do quadro, sem campos de ponto.
- **Sistemas beneficiados:** promo-tarefas, Champions, Finance, Supply, Design, Fast, DP V3
- **Depende de:** 111 (RT-05-07), 117 (RT-05-13), A-12 (etapa 12), A-33 (etapa 33), bloco RT-08
- **Pronto quando:** Coordenador cria uma rotina semanal pela tela e vê 'nasce segunda 08:00, vence sexta 18:00'; colaborador comum não vê a ação; não há campo de ponto na tela.
- **Itens do inventário:** I169, I278, I89, I171

### 119. Pedir confirmação ao excluir ou desligar rotina mostrando as tarefas abertas que dependem dela  `RT-05-15`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Ao clicar em excluir ou desligar, o coordenador lê 'Esta rotina tem 3 tarefas abertas com 2 pessoas; elas continuam abertas e a rotina para de nascer'. Evita apagar sem querer a rotina de um time inteiro.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:436-470 (ConfirmDialog de perigo com a consequência por extenso)
- **Para:** promo-tarefas front (tela Rotinas do cargo, RT-05-14)
- **Como:** Usar o diálogo próprio do promo-tarefas com o texto no padrão do Task Gifts (diz o que se perde) e o número vindo de tarefas_recorrencia_dependentes; botão principal 'Desligar' quando há dependentes, 'Excluir' só quando não há.
- **Regra de negócio:** Confirmação sempre mostra a consequência e a contagem de dependentes; 'manter' não altera nada.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 117 (RT-05-13), 118 (RT-05-14)
- **Pronto quando:** Excluir rotina com dependentes abre diálogo com a contagem e só oferece desligar; escolher 'Manter' não chama o banco.
- **Itens do inventário:** I173, I333

### 120. Mostrar no Task Gifts quanto cada rotina vale e quanto perde  `RT-05-16`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A boa ideia da lista antiga, mostrar ao lado de cada rotina quanto se ganha e quanto se perde, fica no lugar certo: o Task Gifts, que é quem pontua. A pessoa entende o valor da rotina sem que o ponto viaje dentro da tarefa.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:388-394 (linha '+XP / +moedas' e '-atraso / -retrab.' ao lado de cada modelo)
- **Para:** Task Gifts (tela de pesos/extrato da etapa 175 C-12)
- **Como:** Na tabela de pesos e no extrato do Task Gifts, agrupar os tipos rotina_cargo:* e mostrar ganho no prazo e débito por atraso calculados pela faixa × peso × cargo.
- **Regra de negócio:** Valor exibido é sempre o calculado pela camada de pontos, nunca um número gravado na tarefa.
- **Sistemas beneficiados:** Task Gifts, Zapp
- **Depende de:** 60 (RT-03-04), 92 (RT-04-08), bloco RT-04
- **Pronto quando:** Tela do Task Gifts lista cada tipo de rotina com '+valor no prazo / -débito por atraso' igual ao lançamento real de um teste.
- **Itens do inventário:** I89

### 121. Escrever os testes de banco do gerador de rotinas por cargo  `RT-05-17`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Prova, contra o banco, que a rotina nasce certa: semana começa segunda, feriado empurra, mês curto, um por pessoa, cargo vago na fila, série própria sem ponto. Os testes antigos do Task Gifts só simulavam o banco e não garantiam regra nenhuma.

- **De (Task Gifts):** src/test/positionsService.test.ts:103-145 (casos do modelo por cargo, só simulação); supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:553-569
- **Para:** promo-tarefas edge/testes (novo recorrencia-cargo.test.ts, no padrão de prazo.test.ts e idempotencia.test.ts) + src/hooks/tasks/__tests__/recorrencia.test.ts
- **Como:** Casos SQL com feriado no espelho, 2 ocupantes, rodar o gerador 3x, troca de cargo e série pessoal; aproveitar das linhas 103-145 só a lista de cenários (filtrar por cargo, criar com padrões), não o código.
- **Regra de negócio:** Uma ocorrência por série × pessoa × período, sempre em dia útil.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 113 (RT-05-09), 114 (RT-05-10), bloco RT-12
- **Pronto quando:** Suíte nova roda no CI do promo-tarefas com pelo menos 8 casos verdes, incluindo não duplicar e feriado.
- **Itens do inventário:** I327, I35, I34

### 122. Escrever os testes de tela da configuração de rotinas  `RT-05-18`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Garante que a tela não deixa apagar rotina sem mostrar o impacto e que os campos certos (sem ponto) vão para o banco. É o mesmo cuidado que o Task Gifts tinha para cargo, agora aplicado à rotina.

- **De (Task Gifts):** src/test/acaoDestrutivaConfirma.test.tsx:38-61 (excluir mostra nome e contagem; 'manter' não exclui)
- **Para:** promo-tarefas src/components/tasks/__tests__ (teste da tela Rotinas do cargo)
- **Como:** Reescrever os 2 casos de confirmação para a rotina (contagem de tarefas abertas, manter não chama o banco) e um caso de salvar enviando só os campos alterados, no padrão de useWorkItemDraft.test.tsx:99-150.
- **Regra de negócio:** Confirmação com contagem; patch mínimo ao salvar.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 119 (RT-05-15), bloco RT-12
- **Pronto quando:** 3 casos novos verdes no vitest do promo-tarefas; quebrar o texto da contagem faz o teste falhar.
- **Itens do inventário:** I333

### 123. Conferir que a troca de cargo da etapa 36 também devolve as rotinas do cargo antigo  `RT-05-19`

**Tipo:** verificar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Garante que, quando a pessoa muda de cargo, a rotina do cargo antigo que ainda está aberta não fica parada com ela. A regra já está na etapa 36. Aqui só se confere que ela também pega as tarefas que nasceram de uma série de cargo e que, na próxima ocorrência, a rotina já nasce para o novo ocupante.

- **De (Task Gifts):** src/services/positionsService.ts:251-269 (assignUserPosition: ao marcar um cargo novo como primário, só desmarcava o anterior e não mexia em nenhuma tarefa)
- **Para:** promo-tarefas sql (tratamento de colaborador.atualizado da etapa 36 A-36) + ensaio da A-36
- **Como:** Acrescentar ao ensaio da A-36 um caso com 2 tarefas abertas geradas por uma série de alvo cargo (serie_id preenchido) e conferir que o filtro 'tarefas do papel anterior' inclui essas tarefas. Rodar o gerador da RT-05-09 no período seguinte e conferir quem recebe. Não criar um tratamento novo de colaborador.atualizado.
- **Regra de negócio:** A rotina pertence ao cargo, não à pessoa. O cargo e quem o ocupa vêm só do DP V3.
- **Sistemas beneficiados:** promo-tarefas, DP V3, Champions, Finance, Supply, Design, Fast
- **Depende de:** A-36 (etapa 36), 109 (RT-05-05), 113 (RT-05-09)
- **Pronto quando:** No ensaio, trocar o cargo de 1 pessoa que tem 2 rotinas de cargo abertas leva as 2 para a fila do time antigo, com registro no histórico. Na ocorrência seguinte, a rotina do cargo antigo nasce para o novo ocupante (ou vai para a fila, se o cargo ficou vago) e a do cargo novo nasce para a pessoa.
- **Itens do inventário:** I92, I4

### 124. Desligar a aba 'Tarefas por cargo' do Task Gifts e congelar a tabela de modelos  `RT-05-20`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Com a rotina já nascendo no sistema de cada time, a tela de modelos do Task Gifts sai, como manda a etapa 171. A tabela fica sem escrita (0 linhas) para ninguém cadastrar rotina no lugar errado; gestor de qualquer área deixava editar qualquer modelo.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:196-199,268-408,455-470; src/services/positionsService.ts:24-42,173-233; src/hooks/usePositions.ts:68-119; src/test/positionsService.test.ts:103-145; src/test/clientUpdatePayloads.test.ts:73-76; supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1169-1170
- **Para:** Task Gifts V2 (remoção de tela, serviço, hooks e testes + migração que tira escrita de position_task_templates)
- **Como:** Remover a sub-aba, PositionTaskTemplate, o CRUD de modelos, os 4 hooks e os testes de modelo (5 casos + 1 de payload, já cobertos no promo-tarefas pelo patch mínimo); migração revoga insert/update/delete e troca a policy por só leitura. complete_task_score (sem chamador) e usePenaltyRules seguem o destino de RT-03/RT-04.
- **Regra de negócio:** O Task Gifts não é sistema de tarefas (DD-88).
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** 118 (RT-05-14), 121 (RT-05-17), bloco RT-03
- **Pronto quando:** Rota /admin não mostra a sub-aba; grep por 'TaskTemplate' em src só acha tipos gerados; insert em position_task_templates como manager é recusado; build e testes passam.
- **Itens do inventário:** I86, I87, I178, I183, I277, I89, I169, I278, I85, I327, I334, I3, I250

### 125. Trocar a fonte de departamento do ranking e de get_user_department_id para o DP V3  `RT-05-21`

**Tipo:** integrar · **Reaproveitamento:** descartar · **Estado:** a fazer

Antes de largar o cadastro de cargo, o que ainda lê departamento por cargo passa a ler do DP V3; senão guerra, chefão (inclusive o gancho de tarefa) e o ranking por departamento continuam zerados. Hoje já contam nada porque user_positions tem 0 linhas.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:735-749 (get_user_department_id); src/hooks/useWarLeadership.ts:24; supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:43-52 (departamento do ranking pelo cargo primário)
- **Para:** Task Gifts camada de pontos (departamento lido da cópia de colaborador do DP V3 recebida com o evento ou do espelho de acesso)
- **Como:** Reescrever get_user_department_id (última versão em 20261228170000:735-749) para ler o departamento do colaborador espelhado do DP V3. A assinatura fica a mesma, para não quebrar useWarLeadership nem os ganchos de guerra e chefão (20260727231914:39, 20260728131056:26). Trocar também o join com user_positions em get_user_stats_api (última versão em 20261226180000_escopo_gestor_rpcs_relatorio.sql:67-113). Por fim, remover a materializada leaderboard_cache, que nenhuma tela lê (L02), ou trocar o join dela. Coordenar com RT-10.
- **Regra de negócio:** Departamento tem uma fonte só: o DP V3.
- **Sistemas beneficiados:** Task Gifts, DP V3
- **Depende de:** bloco RT-10, bloco RT-02
- **Pronto quando:** get_user_department_id devolve o departamento do DP V3 para uma pessoa sem linha em user_positions; nenhuma função ou view ativa faz join com user_positions.
- **Itens do inventário:** I5, I92, I251

### 126. Retirar do Task Gifts o cadastro de cargo e de vínculo pessoa-cargo  `RT-05-22`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Fecha a terceira fonte de cargo: quem decide cargo e quem ocupa é o DP V3, lido pelo promo-tarefas e pelo Task Gifts. As tabelas não são apagadas aqui porque sucessão e alto potencial ainda as leem; ficam sem escrita até a decisão própria.

- **De (Task Gifts):** src/components/admin/PositionsManager.tsx:192-266,410-454; src/components/positions/PositionFormDialog.tsx:1-56; src/components/admin/positions/AssignmentsTab.tsx:27-114; src/services/positionsService.ts:12-22,44-54,110-170,235-278; src/hooks/usePositions.ts:7-65,122-158; src/test/cargoDialogoTela.test.tsx:1-54; src/test/acaoDestrutivaConfirma.test.tsx:1-61; src/test/positionsService.test.ts:45-101,147-192
- **Para:** Task Gifts V2 (remoção de telas, serviços, hooks e testes; positions/user_positions só leitura)
- **Como:** Remover a aba 'Cargos, funções e tarefas' (AdminPanel.tsx:55,140,264) com PositionFormDialog, AssignmentsTab, CRUD e hooks de cargo e vínculo e os testes de tela e de serviço (2+2+7+3 casos); migração revoga escrita de positions e user_positions (RLS em congela_rls:1171-1172,1341-1343).
- **Regra de negócio:** Cargo e vínculo pessoa-cargo vêm só do Departamento Pessoal V3 (etapa 8 A-08).
- **Sistemas beneficiados:** Task Gifts, DP V3
- **Depende de:** 109 (RT-05-05), 124 (RT-05-20), 125 (RT-05-21)
- **Pronto quando:** Rota /admin sem aba de cargos; grep por 'usePositions' e 'PositionFormDialog' em src vazio; insert em positions como admin recusado; build e testes do Task Gifts passam.
- **Itens do inventário:** I2, I4, I91, I92, I174, I251, I106, I237, I319, I326, I328, I332, I277


---

## Bloco RT-06 — Checklist, aprovação e devolução para retrabalho no motor promo-tarefas (complementa A-06, A-26, A-28)

_Efeito no negócio: quem pediu a tarefa confere o resultado antes de fechar e pode devolver com motivo; o checklist garante que nenhum passo foi pulado. Portar a regra de revisão de complete_task_score (só quem criou ou o chefe rejeita/devolve; colaborador só conclui o que está pendente) como aceite do criador com devolução que reabre e motivo publicado no evento; daí o Task Gifts aplica as faixas de retrabalho e rejeição. Usar o desenho de aprovação em dupla com histórico (2º aprovador diferente) para tarefa de aprovação e robô de dinheiro. Trazer de quest_steps e do editor de etapas a opção de checklist sequencial (uma etapa por vez, só conclui na última), o checklist_modelo das regras, a criação atômica de tarefa com checklist (desfaz se as etapas falharem, sem duplicar ao tentar de novo), a validação zod do modelo e do checklist e a regra de quem edita o quê._

### 127. Levar ao dono as 6 decisões de conferência, retrabalho e dupla aprovação  `RT-06-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Antes de construir, o dono escolhe: (1) quais tarefas passam por conferência de quem pediu (recomendado: tarefa atribuída por outra pessoa sim, tarefa de regra só quando a regra marcar, tarefa própria nunca); (2) prazo da conferência antes do aceite automático (recomendado: 2 dias úteis); (3) desconto do retrabalho (recomendado: o do Task Gifts, 1ª devolução tira 50% e 2ª em diante tira 100% do valor da tarefa); (4) se a rejeição só deixa de dar ponto ou também tira (recomendado: só não dá); (5) se o ponto sai ao concluir ou só depois do aceite; (6) a partir de que valor a aprovação exige 2 pessoas diferentes. Sem isso o motor e o Task Gifts podem ser construídos com regras diferentes.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256,282-289,316; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:324-325; supabase/migrations/20260727183427_72f9c05a-39cb-439b-9460-a965561e3d62.sql:86-100
- **Para:** doc do ecossistema (registro de decisões DD, novo DD de conferência de tarefa) + /home/user/promo-tarefas/CHANGELOG.md
- **Como:** Montar uma página curta com cada pergunta, a opção recomendada e o exemplo de efeito no extrato. Registrar as respostas como DD e copiar a tabela no CHANGELOG do promo-tarefas e no Task_Gifts_V2.md.
- **Regra de negócio:** Quem revisa é quem pediu (criador) ou o chefe imediato do responsável; tarefa própria não tem conferência nem gera ponto ou penalidade.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** DD publicado com as 6 respostas; cada resposta citada nas etapas RT-06-04, RT-06-05, RT-06-09 e RT-06-10; nenhuma pergunta em aberto.
- **Itens do inventário:** I14, I247, I258, I41

### 128. Registrar o que não vem do Task Gifts na revisão e nas etapas de missão  `RT-06-02`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Evita repetir os defeitos: a tarefa devolvida que o colaborador nunca mais consegue entregar ('Tarefa já finalizada'), qualquer gestor da empresa podendo revisar, somar tarefa em 'missões concluídas' (infla conquistas e o score de potencial), XP por etapa de checklist (nunca foi creditado), a função createStep sem uso, o 'declarar no prazo' (o atraso já é medido no dono em horas úteis) e a trilha de aprovação que o gestor consegue apagar e o aprovador que aprova o próprio pedido.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:242,252-254,267-270,323; src/services/questsService.ts:128-138; supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:34; supabase/migrations/20260727183427_72f9c05a-39cb-439b-9460-a965561e3d62.sql:43-100 (review_purchase não compara o aprovador com o dono do pedido); supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1194,1495 (política FOR ALL para gestor e grant de UPDATE/DELETE na trilha purchase_approvals)
- **Para:** /home/user/promo-tarefas/docs (nota de reaproveitamento) + doc do ecossistema Task_Gifts_V2.md
- **Como:** Escrever a lista com o arquivo:linha de origem e o motivo de cada descarte, e o substituto no promo-tarefas (chefe imediato em tarefas_pode, atraso_horas_uteis da ponte, checklist com obrigatório e quem marcou).
- **Regra de negócio:** Atraso é medido pelo sistema dono (horas úteis), nunca declarado por quem conclui; tarefa não conta como missão.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Task Gifts V2
- **Depende de:** 127 (RT-06-01)
- **Pronto quando:** Nota publicada com os 8 descartes (devolvida sem volta, qualquer gestor revisando, tarefa somada em missões, XP por item, createStep sem uso, 'declarar no prazo', trilha apagável, aprovador do próprio pedido), cada um com origem e substituto. Uma revisão confirma que nenhuma etapa deste bloco usa XP por item, quests_completed nem o papel genérico 'manager'.
- **Itens do inventário:** I97, I120, I256

### 129. Criar a regra de quem pode conferir uma tarefa no banco  `RT-06-03`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Só quem pediu a tarefa (criador diferente do responsável) ou o chefe imediato do responsável pode aceitar, devolver ou rejeitar; o responsável nunca confere a própria entrega. Tarefa própria não tem conferência. Troca o 'qualquer gestor ou admin' do Task Gifts pelo chefe imediato, que é a mesma régua já aprovada para mudar prazo.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (nova função tarefas_pode_revisar, ao lado de tarefas_pode_mudar_prazo :107-134)
- **Como:** Nova função security definer tarefas_pode_revisar(responsavel_id, criado_por_id) no mesmo molde de tarefas_pode_mudar_prazo: lê tarefas_meu_colaborador_id e acesso_usuario.chefe_id; retorna falso quando criador = responsável; servidor (service_role) passa. Revoke de public/anon e grant a authenticated.
- **Regra de negócio:** Revisor = criador (se não for o próprio responsável) ou chefe imediato do responsável; o responsável só conclui.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 127 (RT-06-01)
- **Pronto quando:** Teste de banco: responsável recebe falso; criador e chefe recebem verdadeiro; outro gestor sem vínculo recebe falso; tarefa própria recebe falso; chamada como servidor passa.
- **Itens do inventário:** I256, I14, I97

### 130. Abrir a conferência de quem pediu ao concluir, com aceite automático no prazo  `RT-06-04`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quando o responsável conclui uma tarefa que exige conferência, ela fica 'concluída, aguardando conferência' e quem pediu vê isso na fila. Ao aceitar, fecha de vez; se ninguém conferir no prazo decidido, o aceite é automático, para o responsável não ficar travado. Hoje o promo-tarefas não tem nenhum aceite (lacuna L06).

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256,309-317
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (tarefas :356-414, tarefa_quadros :294, regras_tarefa :317-354, gatilho tarefas_antes_de_gravar :484-529, varredura :717-811)
- **Como:** Colunas novas em tarefas: exige_aceite, aceite_status (nao_exige|pendente|aceita|implicita), aceite_ate, aceita_por_id, aceita_em, retrabalhos (int, padrão 0); exige_aceite também em tarefa_quadros e regras_tarefa como padrão; o gatilho força exige_aceite=false quando criador = responsável e marca pendente ao ir para done. Função tarefas_aceitar(p_tarefa_id) protegida por tarefas_pode_revisar e passo extra na varredura diária que vira 'implicita' após aceite_ate (horas úteis).
- **Regra de negócio:** Tarefa própria nunca entra em conferência; conferência esquecida vira aceite automático no prazo; só o revisor aceita.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Task Gifts V2, Zapp Web V2
- **Depende de:** 129 (RT-06-03), 127 (RT-06-01)
- **Pronto quando:** Concluir tarefa atribuída deixa aceite_status=pendente; tarefa própria fica nao_exige; o responsável chamando tarefas_aceitar recebe 42501; a varredura depois do prazo marca implicita uma vez só.
- **Itens do inventário:** I14

### 131. Criar devolver para retrabalho e rejeitar, com motivo e sem beco sem saída  `RT-06-05`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem pediu pode devolver a tarefa com o motivo (ex.: 'faltou o comprovante'): ela volta para 'fazendo', o contador de retrabalhos sobe e o responsável consegue entregar de novo, o que no Task Gifts era impossível (só o gestor fechava). Rejeitar encerra a tarefa como cancelada, com motivo. O histórico mostra quem devolveu, quando e por quê.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:248-254,282-289,316
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (funções tarefas_devolver e tarefas_rejeitar; histórico em tarefa_eventos via tarefas_registrar_evento :636-663)
- **Como:** tarefas_devolver(id, motivo): exige tarefas_pode_revisar, status done com aceite_status=pendente e motivo com 10 ou mais caracteres; volta o status para doing, soma 1 em retrabalhos, devolve aceite_status a nao_exige até a nova entrega e grava o motivo em tarefa_eventos (tipo tarefa.devolvida). tarefas_rejeitar(id, motivo): mesmo controle; vai para cancelled com motivo_cancelamento (coluna que já existe, sql:396) e aceite_status=rejeitada (valor novo, somado ao check criado na RT-06-04). As duas passam pela ponte existente (tarefas_publicar_ponte já publica reaberta ao sair de done e cancelada ao ir para cancelled).
- **Regra de negócio:** Devolução reabre e o responsável conclui de novo; cada devolução conta 1 retrabalho; devolver e rejeitar exigem motivo; só o revisor faz.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Task Gifts V2
- **Depende de:** 130 (RT-06-04)
- **Pronto quando:** Devolver sem motivo é recusado pelo banco; com motivo a tarefa volta a doing com retrabalhos=1 e o responsável conclui de novo sem erro; rejeitar deixa cancelled com motivo; responsável chamando qualquer das duas recebe 42501.
- **Itens do inventário:** I14, I258, I256

### 132. Publicar o motivo da devolução e o número de retrabalhos nos eventos de tarefa  `RT-06-06`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O Task Gifts só consegue aplicar a faixa de retrabalho se o evento disser que foi devolução, com o motivo. Hoje tarefa.reaberta v1 só traz status_anterior. A nova versão leva tipo de reabertura (manual ou devolução), motivo, quem conferiu e o número de retrabalhos; a conclusão leva o retrabalho acumulado e a situação do aceite; a cancelada indica rejeição na revisão.

- **De (Task Gifts):** nenhuma
- **Para:** /home/user/promo-tarefas/contratos/eventos/tarefa.reaberta/v2.json, tarefa.concluida/v3.json, tarefa.cancelada/v3.json, contratos/registro.json, edge/_shared/promo-tarefas/contratos.gerado.ts, sql/promo_tarefas_modelo.sql (tarefas_publicar_ponte :563-633)
- **Como:** Criar as novas versões com os campos opcionais (ausentes quando não se aplicam, padrão jsonb_strip_nulls), regenerar contratos.gerado.ts e publicar as duas versões durante a transição, como já é feito para concluida v1/v2. Se o dono decidir pontuar só no aceite (RT-06-01), criar tarefa.aceita v1.
- **Regra de negócio:** Devolução = reabertura com motivo obrigatório no evento; o consumidor não deduz motivo, lê do evento.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Task Gifts V2, Zapp Web V2
- **Depende de:** 131 (RT-06-05), bloco RT-02
- **Pronto quando:** conferirContrato aprova os novos eventos nos testes de ponte; devolver gera tarefa.reaberta v2 com tipo devolucao, motivo e retrabalhos; o teste de versões cruzadas (edge/testes/cruzada-versoes.ts) passa com consumidor antigo e novo.
- **Itens do inventário:** I14

### 133. Testar no banco o ciclo concluir, devolver, concluir de novo e rejeitar  `RT-06-07`

**Tipo:** portar_teste · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Prova que o fluxo de conferência funciona de ponta a ponta e que o defeito do Task Gifts (devolvida que não pode ser entregue de novo) não volta. Protege a regra de quem revisa contra mudanças futuras.

- **De (Task Gifts):** supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256 (regra a provar; o Task Gifts não tem teste deste fluxo)
- **Para:** /home/user/promo-tarefas/edge/testes/revisao.test.ts (novo, no padrão de edge/testes/ponte.test.ts)
- **Como:** Casos com as pessoas de teste já usadas em ponte.test.ts (responsável, criador, chefe, outro): conclui, devolve com motivo, conclui de novo, devolve de novo (retrabalhos=2), aceita; rejeitar; tarefa própria sem conferência; aceite automático pela varredura; eventos conferidos contra os contratos novos.
- **Regra de negócio:** Responsável sempre consegue reentregar uma devolvida; só criador ou chefe revisam.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 132 (RT-06-06)
- **Pronto quando:** revisao.test.ts com no mínimo 7 casos verdes no CI do promo-tarefas, incluindo 'responsável conclui de novo após devolução' e 'outro gestor não devolve'.
- **Itens do inventário:** I14, I256

### 134. Mostrar Aceitar, Devolver e Rejeitar no painel da tarefa para quem pediu  `RT-06-08`

**Tipo:** portar_ui · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quem pediu vê 'Aguardando sua conferência' no cartão, abre a tarefa e escolhe Aceitar, Devolver (com caixa de motivo obrigatória) ou Rejeitar. O responsável vê 'Devolvida: motivo' e o número de retrabalhos. Há um filtro 'Para conferir'. Os botões só aparecem para quem pode revisar.

- **De (Task Gifts):** nenhuma
- **Para:** /home/user/promo-tarefas/src/components/tasks/shared/WorkItemSheet.tsx, WorkItemCard.tsx, TasksFilterBar.tsx e novo src/hooks/tasks/revisao.ts
- **Como:** O módulo não importa Supabase: tudo passa pela FonteDeTarefas (src/adapter.ts:1-17, conferido por check:isolamento). Somar à FonteDeTarefas métodos opcionais aceitar(id), devolver(id, motivo) e rejeitar(id, motivo), implementados no adaptador da tabela tarefas do motor (que ainda não existe em src/adapters/, onde só há supabaseConversationTasks.ts), e somar a LinhaTarefa os campos aceite_status, retrabalhos e o motivo da última devolução. O hook revisao.ts chama esses métodos e traduz os erros (42501, motivo curto). Sem o método no adaptador, os botões não aparecem. A seção de conferência entra no painel aberto pela A-06, com selo no cartão e filtro na barra. Depende também da A-07 (escolher o responsável na tela): hoje a tela só cria tarefa própria (assigned_to igual a created_by), que nunca tem conferência.
- **Regra de negócio:** Botões de conferência só para criador ou chefe; motivo obrigatório para devolver e rejeitar.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Zapp Web V2
- **Depende de:** 131 (RT-06-05), bloco RT-08
- **Pronto quando:** Teste de tela: responsável não vê os botões; criador vê; Devolver sem motivo não envia; após devolver o cartão mostra 'Devolvida' com o motivo; filtro 'Para conferir' lista só as pendentes do revisor.
- **Itens do inventário:** I14

### 135. Aplicar no Task Gifts as faixas de retrabalho e rejeição lendo o evento  `RT-06-09`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quando chega uma devolução, o Task Gifts estorna o crédito da conclusão (já previsto na etapa 165) e aplica o desconto de retrabalho: 50% na 1ª devolução e 100% da 2ª em diante, conforme decisão do dono. Rejeição segue a decisão (só não dá ponto, ou tira o valor). O número de retrabalhos fica disponível para jogos que premiam 'sem retrabalho'. Tarefa própria nunca pontua nem desconta.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:324-325; supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:282-289,316
- **Para:** Task Gifts camada de pontos (consumidor dos eventos de tarefa e tabela de faixas de RT-04)
- **Como:** Linhas novas na tabela de faixas (tipo retrabalho: retrabalhos=1 → 50%, >=2 → 100%; tipo rejeição), regra no consumidor para tarefa.reaberta v2 tipo devolucao e tarefa.cancelada v3 rejeitada, idempotente por tarefa_dono_id + versao_dono; repassar retrabalhos aos indicadores de RT-10.
- **Regra de negócio:** 1º retrabalho tira 50%, retrabalho repetido tira 100%; rejeição conforme o dono; tarefa própria nunca gera ponto nem penalidade.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 132 (RT-06-06), bloco RT-03, bloco RT-04
- **Pronto quando:** Teste do consumidor: concluir, devolver (estorno mais 50% de desconto), concluir de novo, devolver de novo (100%); evento repetido não desconta duas vezes; evento de tarefa própria (criado_por igual ao responsável) não gera crédito nem desconto; rejeição aplica a opção decidida na RT-06-01.
- **Itens do inventário:** I247, I258, I97

### 136. Exigir segundo aprovador diferente na tarefa de aprovação acima do limite  `RT-06-10`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Pagamentos e liberações acima do valor decidido pelo dono só seguem com duas aprovações de pessoas diferentes; a primeira deixa a tarefa 'aguardando 2ª aprovação'. Quem pediu nunca aprova, e a trilha de decisões não pode ser apagada nem alterada por ninguém, corrigindo as duas falhas do desenho da loja do Task Gifts.

- **De (Task Gifts):** supabase/migrations/20260727183427_72f9c05a-39cb-439b-9460-a965561e3d62.sql:10-20,43-156 (2º aprovador distinto em :86-100); supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1194,1495 (falha a não repetir: trilha alterável e apagável por gestor)
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (tarefa_decisoes criada na A-26)
- **Como:** Na tarefa de aprovação da A-26, campo exige_dupla, definido pela alçada da A-27. A decisão 'primeira_aprovacao' grava o 1º decisor; a 2ª aprovação exige decisor diferente do 1º. A regra 'solicitante não aprova' é reaproveitada da segregação que a A-27 já cria, sem uma segunda checagem. tarefa_decisoes só aceita inclusão: sem grant de update ou delete para ninguém além de service_role, e com gatilho before update/delete que recusa até para coordenador.
- **Regra de negócio:** Acima do limite: duas aprovações de pessoas diferentes; solicitante não aprova; trilha só cresce.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Promo Finance V2, Departamento Pessoal V3
- **Depende de:** 127 (RT-06-01), 129 (RT-06-03)
- **Pronto quando:** Mesmo decisor duas vezes é recusado pelo banco; segundo decisor diferente libera o ramo aprovado; solicitante recusado; recusa na 1ª encerra; update ou delete em tarefa_decisoes falha inclusive para coordenador.
- **Itens do inventário:** I41

### 137. Avisar quem pediu da entrega e o responsável da devolução  `RT-06-11`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quando o responsável conclui uma tarefa que exige conferência, quem pediu recebe 'Fulano entregou: confira até [data]'. Um dia útil antes do aceite automático, recebe um lembrete. Quando a tarefa é devolvida, o responsável recebe 'Devolvida: [motivo]' e sabe na hora que precisa refazer. Sem isso a conferência fica esquecida até o aceite automático e a devolução passa sem ninguém ver, repetindo na prática o beco sem saída do Task Gifts.

- **De (Task Gifts):** nenhuma
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (notificações de tarefa da A-29, disparadas no gatilho tarefas_registrar_evento :636-663 e na varredura :717-811) e src/hooks/tasks/useWorkItemNotifications.ts; entrega pelo Zapp Web V2 conforme a A-29
- **Como:** Três tipos novos de aviso no catálogo da A-29: tarefa.aguardando_conferencia (para o revisor, ao gravar aceite_status=pendente), tarefa.conferencia_vencendo (para o revisor, pela varredura, uma vez só, um dia útil antes de aceite_ate) e tarefa.devolvida (para o responsável, com o motivo). Todos respeitam o horário de expediente e a deduplicação da A-29. O front mostra os avisos pelo useWorkItemNotifications.
- **Regra de negócio:** Toda entrega com conferência avisa quem confere; toda devolução avisa o responsável com o motivo; tarefa própria não gera aviso de conferência.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Zapp Web V2
- **Depende de:** 130 (RT-06-04), 131 (RT-06-05), A-29
- **Pronto quando:** Teste de banco: concluir tarefa com conferência cria 1 aviso para o revisor; a varredura um dia útil antes de aceite_ate cria 1 lembrete e não repete na rodada seguinte; devolver cria 1 aviso para o responsável com o motivo; concluir tarefa própria não cria aviso de conferência.
- **Itens do inventário:** I14, I258

### 138. Testar a dupla aprovação e a trilha que não se apaga  `RT-06-12`

**Tipo:** portar_teste · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Garante que o dinheiro só anda com duas pessoas diferentes e que ninguém some com o rastro da decisão. É a prova que o Financeiro e a auditoria pedem.

- **De (Task Gifts):** supabase/migrations/20260727183427_72f9c05a-39cb-439b-9460-a965561e3d62.sql:86-100 (desenho a provar); supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1194,1495 (falha a não repetir)
- **Para:** /home/user/promo-tarefas/edge/testes/aprovacao.test.ts (novo)
- **Como:** Casos de banco: mesmo aprovador duas vezes; solicitante aprovando (regra da A-27); segundo aprovador válido; recusa no 1º passo encerra; tentativa de update e de delete em tarefa_decisoes como app e como coordenador. Depende da RT-06-10, não mais da RT-06-11.
- **Regra de negócio:** Duas pessoas diferentes; trilha só de inclusão.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 137 (RT-06-11)
- **Pronto quando:** aprovacao.test.ts com no mínimo 6 casos verdes no CI do promo-tarefas, incluindo 'mesmo aprovador duas vezes é recusado' e 'delete em tarefa_decisoes falha para coordenador'.
- **Itens do inventário:** I41

### 139. Criar no banco a opção de checklist em ordem obrigatória  `RT-06-13`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Para processos em que a ordem importa (ex.: conferir antes de enviar), a tarefa pode ter checklist sequencial: só dá para marcar o próximo item, e a tarefa só conclui com todos marcados. No Task Gifts a ordem era só da tela; aqui o banco confere.

- **De (Task Gifts):** supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:28-36; src/pages/MinhasMissoes.tsx:24-28,94-119
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (tarefa_checklist :425-435, tarefas_conferir_checklist :673-697, cópia do modelo em tarefas_processar_evento :985-987)
- **Como:** Coluna checklist_sequencial em tarefas, regras_tarefa e tarefa_modelos (copiada na criação); gatilho antes de gravar em tarefa_checklist: marcar item exige todos de posição menor feitos, desmarcar exige nenhum posterior feito; tarefas_conferir_checklist passa a exigir todos os itens quando sequencial (conclusão por evento continua livre).
- **Regra de negócio:** Checklist sequencial: um item por vez, na ordem, e a tarefa só conclui no último.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 127 (RT-06-01), A-06
- **Pronto quando:** Marcar o item 3 com o 2 pendente é recusado pelo banco (hint checklist_sequencial); concluir com item opcional pendente em checklist sequencial é recusado; conclusão por evento passa.
- **Itens do inventário:** I30, I291

### 140. Levar o modo sequencial às regras de checklist do front  `RT-06-14`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A tela mostra só o próximo item liberado e o botão de concluir a tarefa aparece no último, espelhando a trava do banco, para a pessoa não descobrir pelo erro.

- **De (Task Gifts):** src/pages/MinhasMissoes.tsx:24-28,94-119
- **Para:** /home/user/promo-tarefas/src/hooks/tasks/checklistObrigatorio.ts e src/hooks/tasks/__tests__/checklistObrigatorio.test.ts
- **Como:** Novas funções podeMarcar(itens, id, sequencial) e proximoItem(itens), e opção sequencial em podeConcluir e transicaoComChecklist; o painel da A-06 usa essas funções.
- **Regra de negócio:** A mesma regra do banco, sem divergência entre tela e servidor.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 139 (RT-06-13)
- **Pronto quando:** Testes vitest: só o próximo item é marcável; desmarcar com posterior feito é bloqueado; podeConcluir sequencial exige todos; os testes atuais de checklistObrigatorio.test.ts continuam verdes.
- **Itens do inventário:** I291, I339

### 141. Validar no banco o formato do checklist de regras e modelos  `RT-06-15`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o checklist_modelo aceita qualquer lista JSON; um item vazio ou mal escrito gera checklist estranho em todas as tarefas daquela regra. Passa a valer: até 50 itens, texto de 2 a 100 caracteres, descrição até 500, marca de obrigatório opcional, nada além disso.

- **De (Task Gifts):** src/lib/validations.ts:115-123,153
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (regras_tarefa.checklist_modelo :336, tarefa_modelos da A-33, tarefa_checklist.item)
- **Como:** Função imutável tarefas_checklist_modelo_valido(jsonb) e check constraint (not valid para linhas antigas) em regras_tarefa.checklist_modelo e tarefa_modelos.checklist; check de tamanho em tarefa_checklist.item. Limites adaptados do questStepSchema, sem XP.
- **Regra de negócio:** Checklist de modelo: máx. 50 itens, item com 2-100 caracteres, obrigatório é sim/não.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** bloco RT-05
- **Pronto quando:** Inserir regra com item vazio, 51 itens ou chave desconhecida é recusado; a semente e os testes atuais de modelo.test.ts continuam passando.
- **Itens do inventário:** I129, I120

### 142. Travar quem edita o quê no checklist e no modelo  `RT-06-16`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Hoje o responsável pode renomear e reordenar itens do próprio checklist, o que abre brecha para esvaziar um passo obrigatório. Passa a valer: o responsável só marca e desmarca; incluir, remover, renomear, reordenar ou mudar obrigatório só quem pediu ou o chefe; o modelo e a regra só o autor ou o coordenador.

- **De (Task Gifts):** supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1216-1218; src/test/questBuilderEdicao.test.tsx:123-135
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (grants e políticas de tarefa_checklist :1183-1196; regras_tarefa e tarefa_modelos)
- **Como:** Gatilho em tarefa_checklist que compara colunas alteradas e exige tarefas_pode_revisar para item, posicao e inclusão; política de delete só para revisor; item vindo de regra marcado como travado; mesma ideia do 'só o autor ou admin' da quest, com o chefe imediato no lugar do admin.
- **Regra de negócio:** Responsável executa e marca; quem pediu ou o chefe muda o conteúdo do checklist; autor ou coordenador muda o modelo.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 129 (RT-06-03)
- **Pronto quando:** Responsável renomeando ou reordenando item recebe 42501; marcar feito continua liberado; criador e chefe incluem e removem; servidor passa.
- **Itens do inventário:** I341, I30

### 143. Criar a validação de modelo e checklist no front com mensagens claras  `RT-06-17`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quem monta um modelo ou checklist recebe o erro na hora, no campo certo, com o cursor já nele, em vez de descobrir quando o banco recusa. Corrige o defeito do Task Gifts, em que as regras das etapas nunca rodavam (a tela mandava a lista de etapas vazia).

- **De (Task Gifts):** src/lib/validations.ts:111-157,362; src/pages/QuestBuilder.tsx:46-60,314-319
- **Para:** /home/user/promo-tarefas/src/hooks/tasks/validacaoModelo.ts (novo) e src/hooks/tasks/__tests__/validacaoModelo.test.ts
- **Como:** Funções de validação em TypeScript puro, no mesmo padrão de colaboracao.ts (validarAnexo, MAX_COMENTARIO), sem biblioteca nova: validarItemChecklist, validarChecklistModelo e validarModeloTarefa (título 3-100, descrição até 1000, até 10 etiquetas de 30, SLA em horas úteis, checklist até 50 itens com texto de 2-100). Os limites ficam em constantes compartilhadas com a RT-06-15. Junto vai o helper focarPrimeiroErro, adaptado de validarEtapa e focarCampoDoErro. As regras do questStepSchema e do questFormSchema servem só como lista de limites.
- **Regra de negócio:** Mesmos limites na tela e no banco.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 141 (RT-06-15)
- **Pronto quando:** Teste com a mesma lista de casos inválidos usada no teste de banco: todos recusados pelo zod e pela função SQL; o checklist é validado de verdade (lista com item vazio falha).
- **Itens do inventário:** I129, I131

### 144. Criar o editor de checklist reutilizável, com reordenar também pelo teclado  `RT-06-18`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

Coordenadores montam o checklist de regras e modelos numa lista visual (adicionar, arrastar, remover, marcar obrigatório), sem editar JSON. O mesmo editor aparece no painel da tarefa para quem pode mudar o checklist. Hoje o promo-tarefas guarda checklist_modelo mas não tem nenhuma tela que o edite.

- **De (Task Gifts):** src/components/quest-builder/QuestStepEditor.tsx:20-180 (Reorder :80-87; campos só com texto de exemplo :110,:135)
- **Para:** /home/user/promo-tarefas/src/components/tasks/shared/ChecklistEditor.tsx (novo), usado nas telas da A-12, da A-33 e no painel da A-06
- **Como:** Reescrever no padrão do promo-tarefas a ideia do QuestStepEditor: troca o XP pela marca 'obrigatório' e pela opção 'em ordem', rótulos visíveis em cada campo, botões subir e descer acessíveis pelo teclado além do arrasto, estado vazio com 'Criar primeiro item', validação da RT-06-17 e respeito à trava da RT-06-16 (modo só marcar para o responsável).
- **Regra de negócio:** Editor só para quem pode editar; o responsável vê o checklist em modo marcar.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos), Zapp Web V2
- **Depende de:** 142 (RT-06-16), 143 (RT-06-17), bloco RT-08
- **Pronto quando:** Teste de tela: incluir, reordenar pelo teclado, marcar obrigatório e salvar geram o JSON esperado; campo sem rótulo não passa no teste de acessibilidade; responsável vê só as caixas de marcar.
- **Itens do inventário:** I134, I194, I302

### 145. Criar tarefa com checklist de uma vez só, sem duplicar ao tentar de novo  `RT-06-19`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** parcial

Quando a pessoa cria uma tarefa à mão (ou a partir de modelo) com checklist, nasce tudo ou nada: se um item falhar, a tarefa não fica criada sem checklist; se a internet cair e a pessoa clicar de novo, não sai tarefa repetida. O Task Gifts resolvia isso desfazendo pelo navegador; aqui o banco resolve numa transação, como já faz na criação por regra.

- **De (Task Gifts):** src/hooks/useQuests.ts:85-133
- **Para:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql (função tarefas_criar_com_checklist, índice de chave_idempotencia :406-407) e src/hooks/tasks/useMyWorkItems.ts (:139 generateClientTaskId, :264-279)
- **Como:** Função tarefas_criar_com_checklist(p_tarefa jsonb, p_checklist jsonb, p_chave text) que insere a tarefa e os itens na mesma transação (como tarefas_processar_evento já faz em sql:981-987), valida com tarefas_checklist_modelo_valido e, com a mesma chave, devolve o id que já existe sem inserir itens de novo. A chave entra em chave_idempotencia com prefixo próprio ('manual:{criado_por_id}:{uuid}'), para não colidir com as chaves de negócio das regras no índice único global (sql:406-407). No front, novo método opcional inserirComChecklist na FonteDeTarefas (src/adapter.ts), implementado no adaptador da tabela tarefas e chamado pelo NewTaskDialog e pelo 'usar modelo' da A-33 com o generateClientTaskId (useMyWorkItems.ts:138-141) como uuid.
- **Regra de negócio:** Tarefa e checklist nascem juntos ou não nascem; mesma chave = mesma tarefa.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 141 (RT-06-15), 143 (RT-06-17), A-33
- **Pronto quando:** Checklist com item inválido não deixa tarefa criada; chamar duas vezes com a mesma chave devolve o mesmo id e o mesmo número de itens; itens gravados com posição 0..n na ordem enviada.
- **Itens do inventário:** I126, I297

### 146. Portar os testes de ordem, sequência e permissão do checklist  `RT-06-20`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** parcial

Fecha o bloco provando que o checklist chega na ordem certa, que a ordem obrigatória é respeitada pelo banco (no Task Gifts a conclusão não conferia as etapas) e que só quem pode mexe no conteúdo. A ordem a partir do modelo já tem um teste com 2 itens.

- **De (Task Gifts):** src/test/questCriaAtomica164.test.tsx:48-95; src/test/minhasMissoes.test.tsx:60-93; src/test/questBuilderEdicao.test.tsx:93-210
- **Para:** /home/user/promo-tarefas/edge/testes/modelo.test.ts, edge/testes/checklist.test.ts (novo), src/hooks/tasks/__tests__/useMyWorkItems.idempotencia.test.tsx
- **Como:** Ampliar modelo.test.ts:147-148 para 4 itens e para a função de criação com checklist; checklist.test.ts com sequência (marcar fora de ordem, concluir no último) e permissões (responsável x criador x chefe x servidor); no front, repetir 'nova tentativa não duplica' e 'falha não deixa tarefa órfã' sobre a função.
- **Regra de negócio:** Ordem, sequência e quem edita conferidos no servidor, não só na tela.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas donos)
- **Depende de:** 140 (RT-06-14), 142 (RT-06-16), 145 (RT-06-19)
- **Pronto quando:** Novos testes verdes no CI do promo-tarefas (Deno e vitest); falha proposital no gatilho sequencial faz pelo menos um teste quebrar.
- **Itens do inventário:** I338, I339, I341


---

## Bloco RT-07 — Ações de outros módulos que são tarefas de verdade: PDI, 1:1, plano 5W2H, postmortem, feedback 360

_Efeito no negócio: combinados com prazo e responsável deixam de ficar soltos em telas do Task Gifts e passam a ser tarefas cobradas no sistema dono, conforme a decisão do RT-00. Para cada um: ação de PDI e aviso 'PDI vencendo' (provável DP V3), itens de ação do 1:1 (tarefa atribuída pelo chefe), itens do plano 5W2H de clima/NR-1/ouvidoria, ações de postmortem com varredura diária de atraso (tarefa tipo 'acao_postmortem' no sistema dono do monitoramento, etapa 198 E-07) e pedido de feedback 360 com prazo. Levar ao motor os geradores de plano de ação a partir de diagnóstico como regra que cria um lote de tarefas encadeadas com prazos relativos e idempotência por fator e área. Onde o dono decidir manter no Task Gifts como gestão de pessoas, registrar o descarte com motivo._

### 147. Decidir com o dono o sistema dono de cada uma das cinco estruturas (PDI, 1:1, 5W2H, postmortem, feedback 360)  `RT-07-01`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Hoje há cinco listas de combinados com prazo e responsável soltas em telas do Task Gifts, e dois documentos do plano se contradizem: a etapa 146 (B6-11) manda PDI e ações do 1:1 virarem tarefa no DP V3, e a etapa 172 (C-09) diz que PDI e plano de clima ficam no Task Gifts. Sem essa decisão, ninguém sabe onde a tarefa nasce nem quem cobra.

- **De (Task Gifts):** supabase/migrations/20251223123126_bc9dcc3a-7d2a-4205-99b0-3dc91ca837b0.sql:53-70; 20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:233 e :543-553; 20251225223108_0cefeb56-0f31-454b-8422-7dad048d070f.sql:210-240; 20260712222316_d8f7eabc-3e3b-437f-b041-70b9f3b88f9b.sql:1-14
- **Para:** registro de decisões do ecossistema (promo-ecossistema-docs, DECISOES / MANUAL-ECOSSISTEMA-PROMO-BRINDES.md junto à DD-88)
- **Como:** Levar ao dono uma ficha por estrutura com: o que é, uso em produção (0 PDI, 0 check-in, 0 postmortem, 8 pedidos de feedback pendentes), sistema dono sugerido (DP V3 para PDI, 1:1 e feedback 360; sistema dono do clima/NR-1 para 5W2H; sistema dono do monitoramento para postmortem) e a alternativa 'fica no Task Gifts como gestão de pessoas, sem ser tarefa'. Registrar a resposta como decisão numerada.
- **Regra de negócio:** DD-88: o Task Gifts não é sistema de tarefas. Cada combinado com prazo e responsável vira tarefa no sistema dono ou deixa de ser tratado como tarefa; não existe meio-termo.
- **Sistemas beneficiados:** Task Gifts V2, Departamento Pessoal V3, promo-tarefas
- **Depende de:** bloco RT-00
- **Pronto quando:** Existe decisão registrada com o sistema dono (ou 'fica no Task Gifts, não é tarefa') para cada uma das cinco estruturas, e o conflito entre as etapas 146 e 172 está resolvido por escrito.
- **Itens do inventário:** I47, I48, I50, I51, I165, I166, I167, I226, I227, I228, I229, I230

### 148. Corrigir a documentação e o inventário conforme a decisão das cinco estruturas  `RT-07-02`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Deixa um único texto dizendo onde cada combinado vira tarefa, para que nenhum agente reconstrua tarefa dentro do Task Gifts nem conte o mesmo item em dobro (missão e ponto de tarefa).

- **De (Task Gifts):** nenhuma
- **Para:** promo-ecossistema-docs (MANUAL-ECOSSISTEMA-PROMO-BRINDES.md, seção DD-88) e PLANO-200-ETAPAS-TAREFAS.md (notas nas etapas 146, 172 e 198)
- **Como:** Escrever uma tabela 'estrutura → sistema dono → tipo de tarefa → quem é o responsável → quem pode mudar prazo → origem (atribuida/regra)'. Ajustar o texto da etapa 172 (C-09) ou da 146 (B6-11), o que perdeu, e incluir as ações de postmortem do Task Gifts na lista de módulos da etapa 198 (E-07).
- **Regra de negócio:** Prazo só muda por quem criou ou pelo chefe do responsável (0.15.1); tarefa criada para si mesma não gera ponto nem penalidade.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, Departamento Pessoal V3
- **Depende de:** 147 (RT-07-01)
- **Pronto quando:** A tabela está publicada no manual; as etapas 146, 172 e 198 não se contradizem mais; a etapa 198 cita postmortem_actions do Task Gifts.
- **Itens do inventário:** I166, I167, I229

### 149. Registrar no contrato os cinco tipos de tarefa e os eventos que os criam e fecham  `RT-07-03`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Cada sistema dono passa a avisar o motor com um fato padronizado ('ação de PDI registrada', 'combinado do 1:1 registrado', 'item 5W2H criado', 'ação de postmortem criada', 'pedido de feedback criado/respondido/dispensado'), e o motor sabe que tipo de tarefa abrir. Sem contrato, cada sistema inventaria seu formato.

- **De (Task Gifts):** supabase/migrations/20251223123126_bc9dcc3a-7d2a-4205-99b0-3dc91ca837b0.sql:58-62 (prioridade low..critical, status); 20260712222316_d8f7eabc-3e3b-437f-b041-70b9f3b88f9b.sql:8-9; src/components/engagement/plans/ActionPlanItemList.tsx:22-27
- **Para:** promo-tarefas contratos/eventos/<evento>/ e contratos/registro.json
- **Como:** Criar os contratos dos eventos com os campos mínimos (ref_id do item, responsável, prazo, chefe, área/fator quando houver) e os tipos 'acao_pdi', 'acao_1on1', 'acao_plano_5w2h', 'acao_postmortem' e 'responder_feedback_360'. Fixar no contrato a tradução de prioridade 'critical' do Task Gifts para 'urgent' do motor (regras_tarefa só aceita low/medium/high/urgent, sql/promo_tarefas_modelo.sql:340).
- **Regra de negócio:** Prioridade única no ecossistema: low, medium, high, urgent; 'critical' chega sempre como 'urgent'.
- **Sistemas beneficiados:** promo-tarefas, Departamento Pessoal V3, Task Gifts V2
- **Depende de:** 147 (RT-07-01), bloco RT-02
- **Pronto quando:** Cada evento novo tem contratos/eventos/<evento>/v1.json com exemplo válido e entrada em contratos/registro.json; npm run check:contratos (scripts/check-contratos.mjs) passa; edge/_shared/promo-tarefas/contrato.test.ts passa com a contagem de contratos atualizada (hoje fixa em 39) e valida um exemplo de cada evento novo.
- **Itens do inventário:** I228

### 150. Criar no motor a regra que abre um pacote de tarefas encadeadas com prazos relativos  `RT-07-04`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Hoje uma regra do motor cria uma tarefa por evento. Passa a existir a regra 'pacote': um fato do negócio (fator de clima ruim numa área, risco NR-1, manifestação) abre de uma vez várias tarefas em sequência, cada uma com prazo contado a partir da anterior, e não abre outro pacote para o mesmo fator e área enquanto o anterior estiver aberto.

- **De (Task Gifts):** supabase/migrations/20260726160940_73598534-820c-416f-8663-cb0272ff160a.sql:96-196 (idempotência fator+área :133-144; prazos escalonados :176-192); modelos engagement_action_playbooks :22
- **Para:** promo-tarefas sql/promo_tarefas_modelo.sql (regras_tarefa :317-349 e recepção de evento :894-1017) com nova tabela de itens do pacote
- **Como:** Adicionar à regra os itens do pacote: título, descrição/checklist, responsável por campo ou fila, início e duração em horas úteis (tarefas_prazo_horas_uteis) e o item de que cada um depende. Ao receber o evento, criar as tarefas e ligar a sequência pela tabela de dependências (tarefa_dependencias, 'bloqueada por') que a etapa 31 (A-31) cria. Não usar tarefa_mae_id, que é mãe/filha e não sequência. A trava contra duplicar passa a checar se ainda há tarefa do pacote aberta para a chave_negocio (ex.: '{fator}:{area}'), em vez da chave permanente de hoje (:946, índice único em chave_idempotencia). O código do Task Gifts não é copiado: ele roda no clique do navegador e põe tudo no nome de quem clicou. Depende da etapa 31.
- **Regra de negócio:** Um fato gera um pacote só enquanto houver pacote aberto para a mesma chave; prazos relativos em dias úteis; o responsável vem do evento ou da fila do time, nunca de quem disparou.
- **Sistemas beneficiados:** promo-tarefas, todos os sistemas que usam o motor
- **Depende de:** 149 (RT-07-03), bloco RT-06
- **Pronto quando:** Uma regra de pacote de teste com 3 itens cria 3 tarefas com prazos escalonados e encadeadas; repetir o evento com o pacote aberto não cria nada; após concluir/cancelar o pacote, o evento abre outro. Complementa as etapas 13 (A-13) e 33 (A-33).
- **Itens do inventário:** I49

### 151. Cobrir a regra de pacote com teste de banco  `RT-07-05`

**Tipo:** portar_teste · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Garante que o pacote nunca duplica e que os prazos caem nas datas certas, antes de qualquer sistema usar a regra.

- **De (Task Gifts):** supabase/migrations/20260726160940_73598534-820c-416f-8663-cb0272ff160a.sql:133-144 e :176-192 (comportamento a provar)
- **Para:** promo-tarefas edge/testes/modelo.test.ts (regras_tarefa) e edge/testes/prazo.test.ts (horas úteis e feriados), rodados por scripts/testar-banco.sh
- **Como:** Casos: evento repetido não duplica; evento com área diferente abre outro pacote; pacote encerrado libera novo; prazo pula fim de semana e feriado (tarefa_feriados); responsável vindo de campo e da fila; prioridade 'critical' recebida vira 'urgent'.
- **Regra de negócio:** A mesma da RT-07-04.
- **Sistemas beneficiados:** promo-tarefas
- **Depende de:** 150 (RT-07-04)
- **Pronto quando:** Os casos novos rodam verdes no conjunto de testes do promo-tarefas e falham se a checagem de pacote aberto for removida.
- **Itens do inventário:** I49

### 152. Transformar a ação de PDI em tarefa 'acao_pdi' no sistema dono do PDI  `RT-07-06`

**Tipo:** integrar · **Reaproveitamento:** descartar · **Estado:** decisão pendente do dono

A ação do plano de desenvolvimento (curso, projeto, mentoria) passa a ser tarefa do colaborador com prazo, cobrada no 'Minhas tarefas' e no quadro do chefe, em vez de lista parada numa tela que ninguém avisa. Só vale se a RT-07-01 decidir que PDI sai do Task Gifts.

- **De (Task Gifts):** supabase/migrations/20251223123126_bc9dcc3a-7d2a-4205-99b0-3dc91ca837b0.sql:53-70; src/services/developmentPlanService.ts:107-200
- **Para:** tabela tarefas do promo-tarefas no sistema dono do PDI (provável DP V3; sql/promo_tarefas_modelo.sql:356-404 e tarefa_checklist :425-435), com gravação pela tela do PDI
- **Como:** Ao registrar a ação no sistema dono, gravar a tarefa 'acao_pdi' direto na tabela tarefas com criado_por_id = quem lançou a ação e responsavel_id = o colaborador; prazo = due_date; evidência (evidence_url) como item obrigatório em tarefa_checklist; ref_tipo='pdi' e ref_id do plano. Não usar regras_tarefa: tarefa que nasce de regra sai sempre com origem 'regra' (tarefas_origem, sql:550-561), e aí a ação que o colaborador cria para si pontuaria. A tabela development_plan_actions não é copiada; o Task Gifts só pontua quando lê tarefa.concluida.
- **Regra de negócio:** Ação lançada pelo chefe é tarefa atribuída (pontua); ação que o colaborador cria para si não gera ponto nem penalidade; prazo só muda pelo chefe ou por quem criou.
- **Sistemas beneficiados:** Departamento Pessoal V3, Task Gifts V2, Zapp Web V2
- **Depende de:** 147 (RT-07-01), 149 (RT-07-03), bloco RT-03
- **Pronto quando:** No sistema dono, registrar uma ação de PDI de teste cria a tarefa 'acao_pdi' com prazo e checklist de evidência; concluí-la emite tarefa.concluida e o Task Gifts credita pela regra de origem.
- **Itens do inventário:** I50, I226

### 153. Trocar o aviso e o painel de 'PDI vencido' pela régua de prazo padrão do motor  `RT-07-07`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** decisão pendente do dono

O texto 'sua ação do PDI vence em N dias' existe mas nada o envia, e o painel de vencidas só olha o Task Gifts. Com a ação virando tarefa, o aviso antes do prazo, o atraso e a lista de vencidas para o gestor saem do motor, iguais a qualquer tarefa.

- **De (Task Gifts):** supabase/migrations/20251225230238_0f975e88-ad46-43fc-8b20-3fbe8fe213e0.sql:126 (modelo pdi_action_due sem remetente); src/services/pdiService.ts:111-126; src/hooks/usePDIAlerts.ts:116-141; src/components/admin/PDIAlertsPanel.tsx:33,157; src/services/oneOnOnePreparationService.ts:156,231-347
- **Para:** promo-tarefas src/hooks/tasks/prazoUtil.ts:110-129 (reguaDoPrazo), src/hooks/tasks/useWorkItemNotifications.ts e varredura sql/promo_tarefas_modelo.sql:717-796
- **Como:** Nova migração no Task Gifts que remove o modelo pdi_action_due (criado em 20251225230238:126 e recriado em 20261243000000_reconcilia_catalogo_perdido.sql:181) e tira PDIAlertsPanel do AdminPanel e do ManagerDashboard. A preparação do 1:1 (oneOnOnePreparationService) sai do Task Gifts junto com o 1:1 (RT-07-08). No sistema dono, ela lista as tarefas 'acao_pdi' vencidas do liderado pelo filtro 'overdue' (workItemFilters.ts). O Task Gifts não lê lista de tarefas. Se o dono mantiver o PDI no Task Gifts, registrar o descarte do aviso com o motivo 'não é tarefa'.
- **Regra de negócio:** Aviso de prazo e de atraso de tarefa é um só no ecossistema (motor + central de avisos), sem aviso próprio por módulo.
- **Sistemas beneficiados:** Task Gifts V2, Departamento Pessoal V3
- **Depende de:** 152 (RT-07-06), bloco RT-09
- **Pronto quando:** O Task Gifts não tem mais o modelo pdi_action_due nem o PDIAlertsPanel montado. Uma tarefa 'acao_pdi' de teste com prazo vencido recebe tarefa.atrasada da varredura (tarefas_varrer_atrasos) e aparece para o chefe no filtro 'overdue' do quadro do time no sistema dono.
- **Itens do inventário:** I167, I226, I50

### 154. Transformar cada combinado do 1:1 em tarefa atribuída pelo chefe  `RT-07-08`

**Tipo:** integrar · **Reaproveitamento:** descartar · **Estado:** decisão pendente do dono

O combinado da conversa chefe-colaborador deixa de ser uma linha num JSON sem dono e sem aviso e vira tarefa com responsável, prazo e cobrança. O cartão do 1:1 continua mostrando 'x de y ações concluídas', agora contando as tarefas.

- **De (Task Gifts):** supabase/migrations/20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:224-239 (action_items :233); src/services/checkinsService.ts:41-45 e :155-190; src/pages/Checkins.tsx:89-92,201-202; src/components/checkins/CheckinCard.tsx:66-70
- **Para:** tabela tarefas do promo-tarefas no sistema dono do 1:1 (DP V3 pela etapa 146), com gravação direta pela tela do 1:1 (sql/promo_tarefas_modelo.sql:356-404)
- **Como:** Ao salvar o combinado, a tela do 1:1 grava a tarefa 'acao_1on1' direto na tabela tarefas: criado_por_id = chefe, responsavel_id = quem ficou com a ação, prazo obrigatório, ref_tipo='checkin' e ref_id do 1:1. Assim a origem sai 'atribuida', ou 'propria' quando o chefe fica com a ação. A contagem do cartão lê as tarefas por ref_id. Complementa a etapa 146 (B6-11), que já prevê 'cada ação registrada na 1:1 vira tarefa'.
- **Regra de negócio:** Origem 'atribuida' (sql/promo_tarefas_modelo.sql:550-561): pontua para o liderado; combinado que o chefe assume para si não gera ponto nem penalidade; só o chefe muda o prazo.
- **Sistemas beneficiados:** Departamento Pessoal V3, Task Gifts V2, Zapp Web V2
- **Depende de:** 147 (RT-07-01), 149 (RT-07-03), bloco RT-03
- **Pronto quando:** Registrar um combinado de teste num 1:1 cria a tarefa atribuída com prazo no 'Minhas tarefas' do liderado, e o cartão do 1:1 mostra a contagem vinda das tarefas; o JSON action_items deixa de receber gravações.
- **Itens do inventário:** I51, I227

### 155. Transformar o item do plano 5W2H em tarefa do responsável, com o 5W2H como campos e checklist  `RT-07-09`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** decisão pendente do dono

Hoje o responsável por um item do plano nem enxerga a própria tarefa (a regra de acesso só libera o dono do plano). Como tarefa, quem ficou com o item a vê, recebe aviso e é cobrado no prazo; o dono do plano acompanha pelo quadro.

- **De (Task Gifts):** supabase/migrations/20251225223108_0cefeb56-0f31-454b-8422-7dad048d070f.sql:210-240; RLS 20261228140000_congela_rls_e_grants_producao.sql:711-716; src/services/actionPlansService.ts:5-147; src/pages/ActionPlans.tsx:1-188; src/components/engagement/plans/ActionPlanItemList.tsx:22-27,108-112
- **Para:** promo-tarefas regras_tarefa e tarefas (sql/promo_tarefas_modelo.sql:356-404 e checklist :425-435) no sistema dono do clima/NR-1/ouvidoria
- **Como:** Mapear: o quê → título; por quê e como → descrição; quando início/fim → inicio_previsto/prazo; quem → responsável; custo → etiqueta; status pending/in_progress/completed/cancelled/blocked → todo/doing/done/cancelled/waiting (blocked exige motivo_espera); 'critical' → 'urgent'. Sem tabela própria: o plano vira o ref_id que agrupa as tarefas. Se a RT-07-01 decidir manter no Task Gifts, esta etapa vira descarte (ver RT-07-15).
- **Regra de negócio:** Item de plano lançado por gestor para outra pessoa é tarefa atribuída; responsável sempre enxerga a tarefa que é dele.
- **Sistemas beneficiados:** sistema dono do clima/NR-1, Task Gifts V2, Zapp Web V2
- **Depende de:** 147 (RT-07-01), 149 (RT-07-03)
- **Pronto quando:** Criar um item 5W2H de teste gera tarefa 'acao_plano_5w2h' visível para o responsável (não só para o dono do plano), com prazo e prioridade convertida.
- **Itens do inventário:** I48, I228, I166

### 156. Converter os três geradores de plano de ação em regras de pacote no sistema dono  `RT-07-10`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Fator de clima ruim, risco NR-1 alto ou manifestação da ouvidoria passam a abrir sozinhos, no servidor, o pacote de tarefas do modelo (playbook), cada uma com responsável certo e prazo escalonado, sem depender de alguém clicar no navegador.

- **De (Task Gifts):** supabase/migrations/20260726160940_73598534-820c-416f-8663-cb0272ff160a.sql:96-196; 20260726161955_76f4a445-1f0f-430f-abf1-7218834a3649.sql:11-149; 20260726183048_19ef339e-010a-4695-80e5-3e0448a5bf44.sql:8-70; chamadores src/services/actionPlanGeneratorService.ts:29, src/services/nr1RiskService.ts:141, src/services/opinionsService.ts:128
- **Para:** promo-tarefas regras de pacote (RT-07-04) cadastradas no sistema dono do clima/NR-1/ouvidoria
- **Como:** Os itens de engagement_action_playbooks (e os modelos NR-1/ouvidoria) viram itens das regras de pacote; o evento traz fator, área e responsável sugerido; chave '{fator}:{area}' para clima e NR-1 e '{manifestacao_id}' para ouvidoria. As três funções e os três chamadores saem de uso.
- **Regra de negócio:** Um pacote vivo por fator e área; prazos relativos; responsável pela área/fila, não quem clicou.
- **Sistemas beneficiados:** sistema dono do clima/NR-1, promo-tarefas
- **Depende de:** 150 (RT-07-04), 151 (RT-07-05), 155 (RT-07-09)
- **Pronto quando:** Emitir os três eventos de teste cria os três pacotes com prazos escalonados; repetir não duplica; as funções generate_action_plan_from_* não são mais chamadas pelo front.
- **Itens do inventário:** I49

### 157. Transformar a ação de postmortem em tarefa 'acao_postmortem' no sistema dono do monitoramento  `RT-07-11`

**Tipo:** integrar · **Reaproveitamento:** descartar · **Estado:** decisão pendente do dono

Depois de um incidente, cada ação de acompanhamento vira tarefa do time de TI com responsável avisado, prazo e cobrança; hoje só o admin vê e o responsável nunca sabe que tem algo vencendo.

- **De (Task Gifts):** supabase/migrations/20260712222316_d8f7eabc-3e3b-437f-b041-70b9f3b88f9b.sql:1-14 (tabela), :20-26 (só admin), :37-54 (carimbo de conclusão); src/services/postmortemActionsService.ts:1-37; src/pages/Postmortems.tsx:45-48,212-263,329-375,755-811
- **Para:** promo-tarefas regras_tarefa (sql/promo_tarefas_modelo.sql:317-349) no sistema dono do monitoramento, como item da etapa 198 (E-07)
- **Como:** Regra: 'postmortem.acao_criada' → tarefa 'acao_postmortem', responsável = owner_user_id (ou fila de TI quando só há owner_label), prazo = due_date, prioridade convertida, ref_id = postmortem. O carimbo de conclusão já é do motor (concluida_em). Se o dono mantiver como ferramenta de TI fora do motor, registrar o descarte com o motivo.
- **Regra de negócio:** Ação de incidente é tarefa atribuída ao time de TI; a varredura de atraso é a padrão do motor.
- **Sistemas beneficiados:** sistema dono do monitoramento, Task Gifts V2, Zapp Web V2
- **Depende de:** 147 (RT-07-01), 149 (RT-07-03)
- **Pronto quando:** Criar uma ação de postmortem de teste gera a tarefa 'acao_postmortem' no sistema dono, visível para o responsável no 'Minhas tarefas'; a etapa 198 lista esse módulo como convertido.
- **Itens do inventário:** I47, I165, I229

### 158. Desligar a varredura diária de postmortem do Task Gifts e deixar a tela só leitura  `RT-07-12`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Acaba o terceiro mini-sistema de tarefas do Task Gifts: em vez de um alerta de segurança genérico para o admin, o atraso passa a ser cobrado do responsável pela varredura padrão, em dias úteis.

- **De (Task Gifts):** supabase/migrations/20260712222316_d8f7eabc-3e3b-437f-b041-70b9f3b88f9b.sql:57-115 (check_overdue_postmortem_actions, alerta 1 por dia :94-101); 20261228120000_cron_jobs_e_leaderboard_cache.sql:95-99 (cron 'check-overdue-postmortems' 09:00 UTC); src/App.tsx:340
- **Para:** Task Gifts V2 (migração de desligamento); substituto: promo-tarefas sql/promo_tarefas_modelo.sql:717-796 e :800-811 (tarefas_varrer_atrasos + pg_cron)
- **Como:** Migração que faz cron.unschedule('check-overdue-postmortems') e remove a função check_overdue_postmortem_actions. Nenhuma tela a chama: só aparece em src/integrations/supabase/types.ts:11816, que deve ser regenerado. postmortem_actions fica só leitura (0 postmortems em produção, nada a migrar). A aba de ações da tela de postmortem sai ou vira link para o sistema dono, sem listar tarefas dentro do Task Gifts.
- **Regra de negócio:** Uma só varredura de atraso no ecossistema, que avisa quem é responsável.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 157 (RT-07-11)
- **Pronto quando:** cron.job não tem mais 'check-overdue-postmortems'; check_overdue_postmortem_actions não existe; nenhuma gravação nova em postmortem_actions após o corte; tarefa 'acao_postmortem' de teste vencida é marcada pela varredura do motor.
- **Itens do inventário:** I47, I165, I229

### 159. Transformar o pedido de feedback 360 com prazo em tarefa para quem avalia, fechada pela resposta  `RT-07-13`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Quem foi convidado a avaliar um colega recebe uma tarefa com prazo e aviso; ao enviar a avaliação, a tarefa fecha sozinha. Hoje o prazo é só um campo e 8 pedidos estão parados sem ninguém cobrar.

- **De (Task Gifts):** supabase/migrations/20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:543-553 (feedback_requests, due_date, status pending/in_progress/submitted/skipped); src/components/feedback/FeedbackRequestForm.tsx:53,136,210,242-246; src/services/feedbackService.ts:385-399
- **Para:** promo-tarefas regras_tarefa com conclusao 'por_evento' (sql/promo_tarefas_modelo.sql:338-348) no sistema dono do feedback 360
- **Como:** Regra 'feedback.pedido_criado' → tarefa 'responder_feedback_360' para from_user_id (quem avalia, conforme o formulário :210), com condição relationship neq 'self'. Prazo = due_date ou SLA padrão quando vazio; chave_negocio '{request_id}'; evento_conclusao 'feedback.respondido'; 'skipped' cancela. A autoavaliação (relationship 'self') não passa pela regra: vira tarefa criada pela própria pessoa (criado_por_id = responsavel_id, origem 'propria'), fechada à mão. O formulário não é copiado.
- **Regra de negócio:** A autoavaliação (avaliador = avaliado) fica fora da regra e é tarefa própria: não gera ponto nem penalidade. O pedido a outra pessoa nasce pela regra (origem 'regra') e pontua normalmente.
- **Sistemas beneficiados:** Departamento Pessoal V3, Task Gifts V2, Zapp Web V2
- **Depende de:** 147 (RT-07-01), 149 (RT-07-03)
- **Pronto quando:** Criar um pedido de teste gera a tarefa para quem avalia; enviar a avaliação a conclui por evento; dispensar o pedido a cancela; autoavaliação não pontua.
- **Itens do inventário:** I230

### 160. Levar para o motor os itens ainda abertos (8 pedidos de feedback) e confirmar zero nos demais  `RT-07-14`

**Tipo:** migrar_dado · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Nenhum combinado aberto se perde na troca: os 8 pedidos de feedback pendentes viram tarefas com o prazo que tinham, e fica provado que PDI, 1:1 e postmortem não têm nada aberto (relatório do banco: 0).

- **De (Task Gifts):** supabase/migrations/20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:543-553 (feedback_requests pendentes); development_plan_actions, checkins.action_items, action_plan_items, postmortem_actions (tabelas citadas nas etapas anteriores)
- **Para:** promo-tarefas edge/tarefas-inbox (eventos retroativos) no sistema dono
- **Como:** Consulta somente leitura no banco do Task Gifts lista os itens não concluídos de cada estrutura. Para cada um, emitir o evento de criação com chave igual ao id original (idempotente, pode rodar duas vezes). Item já vencido entra com prazo = data do corte + SLA padrão do tipo, e o prazo original vai na descrição. Assim a varredura não publica tarefa.atrasada sobre atraso de antes do corte.
- **Regra de negócio:** Migração não cria débito por atraso anterior ao corte.
- **Sistemas beneficiados:** Task Gifts V2, Departamento Pessoal V3
- **Depende de:** 159 (RT-07-13), 152 (RT-07-06), 154 (RT-07-08), 155 (RT-07-09), 157 (RT-07-11)
- **Pronto quando:** Contagem de abertos no Task Gifts = contagem de tarefas criadas por origem retroativa; rodar de novo não duplica; nenhum débito de atraso gerado pela migração.
- **Itens do inventário:** I230, I47, I48, I50, I51

### 161. Registrar o descarte do que fica no Task Gifts como gestão de pessoas e tirar o XP que é exibido e nunca pago  `RT-07-15`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** decisão pendente do dono

Para o que o dono decidir manter no Task Gifts, fica escrito que aquilo não é tarefa (não gera ponto de tarefa, não entra em missão como tarefa, não tem varredura de atraso), evitando contar em dobro. E o XP mostrado nas telas, que nunca é pago (RH-12), some, para ninguém esperar pontos que não vêm.

- **De (Task Gifts):** supabase/migrations/20251223123126_bc9dcc3a-7d2a-4205-99b0-3dc91ca837b0.sql:67 (xp_reward 50 da ação de PDI); 20251225223108_0cefeb56-0f31-454b-8422-7dad048d070f.sql:172-207 (action_plans, xp_reward 200); 20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:224-239 (checkins, xp_reward 50); 20261243010000_conquista_desbloqueada_no_servidor.sql:106-109
- **Para:** Task Gifts V2 (telas de PDI, plano de ação e 1:1) e registro de decisões
- **Como:** Uma linha por estrutura mantida com o motivo ('gestão de pessoas, não é tarefa, decisão RT-07-01'); esconder ou zerar xp_reward nas telas; a conquista que conta ações de PDI passa a contar tarefas 'acao_pdi' concluídas lidas do fato tarefa.concluida, se o PDI tiver saído.
- **Regra de negócio:** Ponto por combinado só existe via tarefa.concluida; item de gestão de pessoas que ficou no Task Gifts não pontua como tarefa (alinha com a etapa 172 C-09).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 147 (RT-07-01), 148 (RT-07-02)
- **Pronto quando:** Nenhuma tela de PDI, plano de ação ou 1:1 mostra XP que não é pago; o registro de descarte cita cada estrutura mantida e o motivo; a conquista de PDI usa a fonte certa.
- **Itens do inventário:** I166, I167, I48, I50, I51

### 162. Verificar de ponta a ponta as cinco estruturas e travar novas gravações nas tabelas antigas  `RT-07-16`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Prova para o dono que cada combinado (PDI, 1:1, item 5W2H, ação de postmortem, pedido de feedback) nasce como tarefa no sistema dono, aparece no 'Minhas tarefas' do Zapp, é cobrado no atraso e pontua no Task Gifts só pela leitura de tarefa concluída.

- **De (Task Gifts):** src/services/developmentPlanService.ts:107,169; src/services/checkinsService.ts:155-190; src/services/actionPlansService.ts:5-147; src/services/postmortemActionsService.ts:14-37; src/services/feedbackService.ts:385-399
- **Para:** promo-tarefas edge/testes (bancada) e Task Gifts V2 (caixa de entrada de pontos)
- **Como:** Roteiro com um caso de cada estrutura em ambiente de teste: criar, ver no Zapp, deixar vencer, concluir, conferir crédito no extrato do Task Gifts. No Task Gifts, revogar escrita nas tabelas antigas que saíram (ou gatilho que recusa insert) e procurar por inserts remanescentes nos serviços.
- **Regra de negócio:** DD-88 cumprida: o Task Gifts não grava tarefa, só pontua a partir do fato.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, Departamento Pessoal V3, Zapp Web V2
- **Depende de:** 153 (RT-07-07), 154 (RT-07-08), 156 (RT-07-10), 158 (RT-07-12), 160 (RT-07-14), 161 (RT-07-15), bloco RT-13
- **Pronto quando:** Os cinco casos passam no roteiro com evidência (prints/consultas); insert nas tabelas antigas descartadas é recusado; busca no código do Task Gifts não acha gravação nova nessas tabelas.
- **Itens do inventário:** I47, I48, I49, I50, I51, I165, I166, I167, I226, I227, I228, I229, I230


---

## Bloco RT-08 — Telas, padrões de UI, hooks e validações levados ao front do promo-tarefas (complementa A-06, A-07, A-12, A-33, A-34)

_Efeito no negócio: as telas de tarefa de todos os sistemas ganham o que o Task Gifts já tinha de bom, sem reinventar. Reaproveitar do construtor de missão: assistente em passos com validação por passo e foco no campo do erro, rascunho local com validade de 7 dias e aviso de sair sem salvar (no NewTaskDialog, opcional), editor de etapas com arrastar para reordenar como editor do checklist, prazo da tarefa. Do lado do colaborador, o cartão com etapas e barra de progresso vira o checklist no painel. Diálogo de atribuir com quem já participa vira escolha de responsável, observadores e coexecutores. Lista/estatística do gestor e relatório 'começou e não fechou' viram relatório por time e painéis de SLA e atrasos (E-01/E-02). Link direto da busca para a tarefa, estado vazio padrão, tokens de cor, foco e redução de movimento. Descartar com motivo: hooks e serviços mortos de pontuação, tipos de positionsService, toasts de jogo, MicroQuestCard e seu passo do tour, esqueleto de lista, animações de jogo e histórias do Storybook._

### 163. Decidir com o dono se a tarefa em digitação deve sobreviver ao fechar a aba  `RT-08-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Hoje, no promo-tarefas, o rascunho da Nova tarefa fica só na memória (rascunhoDaCaptura.ts:24-39): se a pessoa fechar a aba ou der F5, perde o que digitou. O Task Gifts guarda o rascunho no navegador, com versão do formato e validade de 7 dias, e oferece 'retomar'. O dono decide se quer esse recurso. Vale pouco, porque a tarefa é curta, e há o risco de alguém retomar texto velho.

- **De (Task Gifts):** src/hooks/useDraftAutosave.ts:4-7,22-52; src/pages/QuestBuilder.tsx:61-75,121-152
- **Para:** doc do ecossistema (decisões do RT-00) + promo-tarefas src/components/tasks/shared/new-task/rascunhoDaCaptura.ts
- **Como:** Apresentar as duas opções em linguagem simples: (a) manter como está; (b) gravar no navegador, por pessoa e sistema, com validade de 7 dias e versão. Registrar a resposta na lista de decisões do RT-00.
- **Regra de negócio:** Rascunho nunca vira tarefa sozinho: só existe no aparelho de quem digitou e expira em 7 dias.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** bloco RT-00
- **Pronto quando:** A decisão (a) ou (b) está registrada na lista de decisões, com data. A RT-08-22 está marcada como 'fazer' ou 'descartar'.
- **Itens do inventário:** I137, I193, I304, I343

### 164. Definir e aplicar o estorno de tarefa depois que a liga da semana já fechou  `RT-08-02`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quem subiu de liga por uma tarefa que depois foi reaberta não é rebaixado de volta, mas o estorno aparece no extrato e desconta do XP da semana atual. Assim a liga fechada não muda e ninguém ganha ponto que perdeu.

- **De (Task Gifts):** supabase/migrations/20261237070000_fechamento_semanal_de_ligas.sql:17-30,43-110 (fechar_ciclo_ligas promove, rebaixa e zera weekly_xp); supabase/migrations/20261241060000_ligas_xp_semanal_no_servidor.sql:4-16
- **Para:** camada de pontos do Task Gifts (estorno da RT-03-12 e liga semanal)
- **Como:** O estorno sempre lança no extrato; se a semana do crédito já fechou, o desconto vai para weekly_xp da semana corrente (com piso em zero) e o histórico da liga não é reescrito.
- **Regra de negócio:** Período fechado não reabre; estorno tardio desconta no período aberto.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 68 (RT-03-12), 263 (RT-12-15)
- **Pronto quando:** Teste de banco: crédito na semana 1, fechamento, estorno na semana 2 deixa league_history intacto e reduz o weekly_xp da semana 2.
- **Itens do inventário:** NOVO-14

### 165. Remover do front os tipos de ficha e penalidade e marcar a saída dos tipos de regra e modelo  `RT-08-03`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O tipo TaskScore descreve a tabela de 'tarefa pontuada' que não será levada para o promo-tarefas e fica sem uso depois da RT-08-02. TaskPenalty, PenaltyRule e PositionTaskTemplate continuam vivos: TaskPenalty alimenta a lista de penalidades (getTaskPenalties e useTaskPenalties, que a RT-08-04 mantém) e os outros dois servem às telas de admin. Eles saem quando a RT-04 (faixas de bônus e penalidade, com extrato) e a RT-05 (modelo por cargo vira regra recorrente) entregarem.

- **De (Task Gifts):** src/services/positionsService.ts:12-108 (TaskScore, TaskPenalty, PenaltyRule, PositionTaskTemplate); usados em src/components/admin/PenaltyRulesManager.tsx e PositionsManager.tsx
- **Para:** Task Gifts src/services/positionsService.ts
- **Como:** Logo depois da RT-08-02, apagar TaskScore e os apelidos TaskScoreInsert e TaskScoreStatus (positionsService.ts:8-10 e 56-79). Pôr um comentário de saída em TaskPenalty, PenaltyRule e PositionTaskTemplate apontando para a RT-04 e a RT-05, e apagá-los junto com a lista de penalidades e as telas antigas.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** 296 (RT-13-24), 87 (RT-04-03), bloco RT-04, bloco RT-05
- **Pronto quando:** Nenhum arquivo em src/ (fora src/integrations/supabase/types.ts) usa TaskScore, TaskScoreInsert ou TaskScoreStatus, e o type-check passa. Depois da RT-04 e da RT-05, TaskPenalty, PenaltyRule e PositionTaskTemplate também somem e o type-check continua passando.
- **Itens do inventário:** I275

### 166. Guardar o crédito de quem ainda não tem perfil e lançar quando o perfil for ligado  `RT-08-04`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quem entra no Task Gifts depois recebe os pontos das tarefas que já fez desde o lançamento, sem lançamento manual. A fila de eventos não trava por causa de uma pessoa sem cadastro.

- **De (Task Gifts):** nenhuma (o vínculo perfil↔colaborador é criado na RT-02-07; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:72-73 usava e-mail e perdia quem não casava)
- **Para:** camada de pontos do Task Gifts (consumidor e espelho de tarefa)
- **Como:** O consumidor grava o espelho mesmo sem perfil e marca o crédito como pendente pela matrícula do DP; ao ligar o perfil (RT-02-07), uma função lança os pendentes com a mesma chave do evento.
- **Regra de negócio:** Crédito pendente vale por 90 dias; o lançamento posterior usa a chave original e não duplica.
- **Sistemas beneficiados:** Task Gifts V2, DP V3
- **Depende de:** 43 (RT-02-07), 45 (RT-02-09), 50 (RT-02-14)
- **Pronto quando:** Teste de banco: evento de colaborador sem perfil fica pendente e a fila segue; ligar o perfil lança 1 crédito; religar não lança outro.
- **Itens do inventário:** NOVO-15

### 167. Remover os toasts de jogo que nunca disparam (GamificationContext e gamified-toast)  `RT-08-05`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O provedor está montado, mas ninguém chama useGamification: nenhum aviso de XP, moedas ou missão aparece. O aviso de pontos ganhos por tarefa virá da central de avisos do Zapp (RT-09), não de um toast solto.

- **De (Task Gifts):** src/contexts/GamificationContext.tsx:27-96; src/components/ui/gamified-toast.tsx:11,64,278-290; provedor montado em src/components/Providers.tsx:122
- **Para:** Task Gifts src/contexts/GamificationContext.tsx, src/components/ui/gamified-toast.tsx, src/components/Providers.tsx
- **Como:** Tirar o GamificationProvider de Providers.tsx:122, apagar o contexto e os toasts que só ele usa, e conferir com a busca que nada mais importa esses arquivos.
- **Regra de negócio:** O aviso de pontos por tarefa passa pela central de avisos (DD-80), com o mesmo texto em todos os sistemas.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** bloco RT-09
- **Pronto quando:** A busca por useGamification|GamificationProvider em src/ não acha nada; o app abre sem erro; os testes passam.
- **Itens do inventário:** I221

### 168. Remover o MicroQuestCard e o passo do tour que promete 'tarefas rápidas'  `RT-08-06`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O tour de boas-vindas apresenta 'Micro quests: tarefas rápidas de 2 a 5 minutos', mas o cartão nunca aparece na tela, tem cronômetro falso e texto em inglês. O colaborador novo ouve a promessa de um recurso de tarefa que não existe.

- **De (Task Gifts):** src/components/ui/micro-quest-card.tsx:12-269 (cronômetro 'para demo' 53; textos em inglês 167, 250; data-tour 242); src/components/onboarding/tours/dashboardTour.ts:32-38
- **Para:** Task Gifts src/components/ui/micro-quest-card.tsx e src/components/onboarding/tours/dashboardTour.ts
- **Como:** Apagar micro-quest-card.tsx e o passo 'micro-quests' do dashboardTour.ts (linhas 32-38). Tirar também a linha 'src/components/ui/micro-quest-card.tsx' da lista ARQUIVOS_DE_JOGO em src/test/coresDeJogoSeguemTema.test.ts:15: esse teste lê o arquivo do disco e falha se ele sumir. Conferir que o tour passa para o próximo passo sem buraco.
- **Regra de negócio:** O tour só apresenta o que existe na tela. Tarefa se faz no sistema do time.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** bloco RT-00
- **Pronto quando:** A busca por MicroQuest|micro-quest em src/ não acha nada, incluindo src/test/coresDeJogoSeguemTema.test.ts. O vitest passa e o tour do painel roda do começo ao fim sem passo órfão.
- **Itens do inventário:** I222, I223

### 169. Registrar o que não será portado ao promo-tarefas: esqueleto, estado vazio, animações de jogo e padrão de 3 camadas  `RT-08-07`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O promo-tarefas já tem tudo isso, mais completo: esqueletos de cartão e de coluna, estado vazio para filtro, coluna e política, tokens de movimento curtos e o mesmo desenho serviço, hook e componente com adaptador. Registrar evita que alguém copie a versão do Task Gifts por engano e deixe duas versões do mesmo componente.

- **De (Task Gifts):** src/components/ui/loading-state.tsx:199-221 (QuestListSkeleton, sem uso); src/components/ui/empty-state.tsx:9-140; PADROES_LAYOUT_UX.md:632-708 (animações), 1422-1511 (3 camadas)
- **Para:** doc do ecossistema (lista de reaproveitamento do Task Gifts) + Task Gifts src/components/ui/loading-state.tsx
- **Como:** Apagar QuestListSkeleton, que ninguém usa. Na lista de reaproveitamento, anotar o equivalente do promo-tarefas para cada item (WorkItemCardSkeleton.tsx, BoardColumnSkeleton.tsx, TasksEmptyState.tsx:13-50, src/lib/motion.ts, src/adapter.ts). O EmptyState continua no Task Gifts para as telas de missão.
- **Regra de negócio:** Tela de tarefa é sóbria: sem animação de celebração.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros), Task Gifts
- **Depende de:** bloco RT-00
- **Pronto quando:** QuestListSkeleton foi apagado e os testes passam; a lista de reaproveitamento traz os 4 itens com o motivo e o arquivo equivalente.
- **Itens do inventário:** I224, I225, I232, I234

### 170. Remover as histórias do Storybook 'Gamification/Quests'  `RT-08-08`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

É só vitrine de cartões de missão (ativa, concluída, bloqueada, diárias), não é tela do app nem componente de tarefa. Mantê-las faz parecer que existe um catálogo de 'tarefas' no Task Gifts.

- **De (Task Gifts):** src/stories/gamification/Quests.stories.tsx:1-327
- **Para:** Task Gifts src/stories/gamification/Quests.stories.tsx
- **Como:** Apagar o arquivo, ou movê-lo para fora da pasta de histórias se o Storybook ainda for usado para missões, e conferir que o build do Storybook continua passando.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** 168 (RT-08-06)
- **Pronto quando:** O arquivo não existe mais e build-storybook (se configurado) e o type-check passam.
- **Itens do inventário:** I149, I235

### 171. Documentar os defeitos das telas de penalidade e cargo como o que não copiar nas telas de tarefa  `RT-08-09`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

As telas de regra de penalidade e de cargo não mostram 'carregando' nem 'vazio', as chaves liga/desliga não têm nome para leitor de tela e o resumo esconde o valor fixo da penalidade. Esses defeitos viram itens de uma lista de conferência obrigatória para toda tela nova de tarefa: modelo, regra e checklist.

- **De (Task Gifts):** src/components/admin/PenaltyRulesManager.tsx:21 (isLoading ignorado), 220-243 e 287-290 (chaves sem rótulo), 281-284 (resumo só com %); src/components/admin/PositionsManager.tsx:47
- **Para:** promo-tarefas README.md (seção nova 'Conferência de tela nova', junto do contrato do hospedeiro)
- **Como:** Acrescentar ao guia do promo-tarefas uma lista de conferência: estado carregando, vazio e erro; rótulo acessível em switch e botão de ícone; resumo de regra mostrando todos os valores. Citar as linhas do Task Gifts como exemplo do que evitar.
- **Regra de negócio:** Toda tela de configuração de tarefa mostra carregando, vazio e erro, e todo controle tem nome acessível.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** bloco RT-00
- **Pronto quando:** O guia do promo-tarefas tem a lista com os 3 itens; as RT-08-12, 13 e 15 citam a lista no critério de pronto.
- **Itens do inventário:** I176

### 172. Aplicar no débito diário a regra de prazo prorrogado depois do atraso  `RT-08-10`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O sistema faz exatamente o que o dono decidiu, sem caso especial manual. O colaborador vê no extrato por que o débito parou ou foi devolvido.

- **De (Task Gifts):** nenhuma
- **Para:** camada de pontos do Task Gifts (lançamento da RT-04-09 e registro de estado da RT-03-08)
- **Como:** Ao receber tarefa.atualizada com prazo novo, o consumidor grava no registro de estado o novo prazo e, conforme a RT-04-22, só suspende os débitos futuros ou lança estorno das linhas já debitadas com a mesma chave.
- **Regra de negócio:** Conforme a RT-04-22.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** RT-04-22, 93 (RT-04-09), 64 (RT-03-08)
- **Pronto quando:** Teste de banco: tarefa com 2 débitos e prazo prorrogado segue a decisão (fica ou estorna) e não gera débito no período novo.
- **Itens do inventário:** NOVO-17

### 173. Levar a ideia de validar por passo e focar o primeiro campo com erro para os formulários de tarefa  `RT-08-11`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** parcial

Quem tenta salvar com erro cai direto no campo errado, inclusive quem usa teclado ou leitor de tela. Hoje o NewTaskDialog marca o título como inválido (TaskTitleField.tsx:47) mas não leva o foco até ele.

- **De (Task Gifts):** src/pages/QuestBuilder.tsx:40-60 (validarEtapa, focarCampoDoErro)
- **Para:** promo-tarefas src/components/tasks/shared/new-task/focarPrimeiroErro.ts (novo), usado no avançar de passo do ModeloTarefaWizard (RT-08-12) e no Ctrl+Enter do NewTaskDialog (NewTaskDialog.tsx:169-172, 233-236)
- **Como:** Helper que recebe a lista {campo, mensagem} da RT-08-10 e, no próximo quadro de animação, foca o primeiro id com aria-invalid. Usar no salvar do NewTaskDialog e no avançar de passo da RT-08-12.
- **Regra de negócio:** Não se avança nem se salva com campo obrigatório vazio. O foco vai ao primeiro erro.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 143 (RT-06-17)
- **Pronto quando:** Teste 1: no NewTaskDialog, com o título vazio, Ctrl+Enter no campo de prazo leva o foco ao título, que fica com aria-invalid=true e mensagem ligada por aria-describedby. Teste 2: no assistente da RT-08-12, avançar o passo 1 com o título vazio foca o título.
- **Itens do inventário:** I131

### 174. Montar a tela de modelo de tarefa e de regra como assistente em passos com revisão  `RT-08-12`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

O coordenador cria um modelo ('Homologar fornecedor') ou uma regra em 3 passos curtos: Básico; Checklist e prazo; Revisão. Ele vê a prévia antes de gravar e pode 'salvar e criar outro'. Formulário longo assusta menos e erra menos. O conteúdo de jogo (XP, moedas, ícone) não vem.

- **De (Task Gifts):** src/pages/QuestBuilder.tsx:24-622 (passos 34-52; salvar 297-370; painel 'publicada' 413-450; navegação 474-525; aviso de sair 589-605)
- **Para:** promo-tarefas src/components/tasks/config/ModeloTarefaWizard.tsx (novo), usado pela tela de A-12 e pelo cadastro de A-33
- **Como:** Reescrever no padrão do promo-tarefas: passos com validação da RT-08-10, foco da RT-08-11, prévia reaproveitando TaskPreview.tsx, aviso de sair sem salvar no mesmo alertdialog de WorkItemSheet.tsx:257-270 e lista de conferência da RT-08-09. Complementa a etapa 12 (A-12) e a 33 (A-33) sem duplicá-las.
- **Regra de negócio:** Regra nova grava em 'ensaio' (A-12). O modelo não define pontos. Tarefa criada para si a partir do modelo continua sem ponto nem penalidade.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 143 (RT-06-17), 173 (RT-08-11), 171 (RT-08-09), bloco RT-05
- **Pronto quando:** Teste de tela: o passo 1 vazio não avança e foca o erro; a revisão mostra o resumo; 'salvar e criar outro' grava e limpa o formulário; fechar com alteração pede confirmação; o build passa.
- **Itens do inventário:** I130, I192, I303

### 175. Trocar a lista de ações do PDI pelas tarefas acao_pdi do motor  `RT-08-13`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

O gestor continua vendo no PDI quantas ações estão feitas e quais estão atrasadas, mas cada ação passa a ser uma tarefa normal: abre o painel da tarefa, com checklist, comentários e prazo. Criar ação no PDI cria a tarefa.

- **De (Task Gifts):** src/components/admin/pdi/PlanDetailView.tsx:64-66 (progresso por ações concluídas), :131-144 e :183 (criar ação com data), :195 (status da ação); src/components/admin/DevelopmentPlanManager.tsx:33-131; src/pages/Pdi.tsx:100-140,299-330 (modelos de ações)
- **Para:** front do sistema dono do PDI (componentes do promo-tarefas: lista e painel da tarefa)
- **Como:** Na tela do plano, substituir a lista local pela lista filtrada do promo-tarefas (tipo acao_pdi, vínculo com o plano) e o botão 'nova ação' pela criação de tarefa com o vínculo preenchido. A barra de progresso lê o agregado de tarefas do plano.
- **Regra de negócio:** Ação de PDI criada pelo próprio colaborador para si mesmo segue a regra geral: não pontua.
- **Sistemas beneficiados:** sistema dono do PDI (RT-07-01), promo-tarefas
- **Depende de:** 152 (RT-07-06), RT-07-17
- **Pronto quando:** Teste de tela: criar ação no plano gera tarefa acao_pdi com o vínculo do plano; o progresso do plano bate com o agregado do motor; nenhuma chamada grava em development_plan_actions.
- **Itens do inventário:** NOVO-02

### 176. Trocar 'prazo em dias' por SLA em horas úteis no modelo e garantir que o prazo seja aplicado  `RT-08-14`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** parcial

No Task Gifts o prazo da missão é gravado e mostrado, mas nunca vence, e o limite de participantes é ignorado. No modelo de tarefa, o prazo vira SLA em horas úteis que de fato calcula o vencimento da tarefa criada, com o semáforo de SLA.

- **De (Task Gifts):** src/pages/QuestBuilder.tsx:99,186-189,337; src/components/quest-builder/QuestFormSections.tsx:110-190; src/components/manager/QuestStatsModal.tsx:100-106
- **Para:** promo-tarefas ModeloTarefaWizard (passo 'Checklist e prazo') + src/hooks/tasks/prazoUtil.ts:39-61 (prazoDoSla/statusSla)
- **Como:** Campo 'Prazo' do assistente em horas ou dias úteis, gravado como sla_horas_uteis, com prévia 'vence em <data>' calculada por prazoDoSla (prazoUtil.ts:39-41). Na criação por regra o banco já aplica o SLA (tarefas_prazo_horas_uteis em sql:957-958). Falta aplicar o mesmo cálculo quando a tarefa nasce de modelo escolhido à mão (A-33). O limite de participantes não vem (a tarefa tem um responsável e coexecutores, RT-08-17).
- **Regra de negócio:** O prazo nasce do SLA do modelo em horas úteis. Depois, só muda por quem criou ou pelo chefe do responsável (0.15.1).
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 174 (RT-08-12)
- **Pronto quando:** Teste: um modelo com SLA de 16 h úteis, usado numa sexta às 17h, cria tarefa que vence na terça seguinte às 13h, pelo expediente padrão das 08h às 18h (1 h na sexta, 10 h na segunda, 5 h na terça). A prévia do assistente mostra a mesma data. Quando o responsável tenta mudar o prazo, recebe prazo_travado.
- **Itens do inventário:** I132

### 177. Mostrar o checklist no painel da tarefa com passos riscados, passo atual e barra de progresso  `RT-08-15`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem executa vê dentro da tarefa o que falta: itens riscados, próximo item em destaque, '3 de 5' e barra de %. O Concluir só libera quando os obrigatórios estão feitos. Diferente da missão, tarefa sem checklist conclui normalmente, e marcar item não dá ponto nem conclui sozinho.

- **De (Task Gifts):** src/pages/MinhasMissoes.tsx:19-124 (cartão: etapa atual, %, riscado, botões 'Concluir esta etapa' e 'Concluir missão')
- **Para:** promo-tarefas src/components/tasks/shared/sheet/ChecklistSection.tsx (novo) em WorkItemSheet.tsx:503-672
- **Como:** Seção visual baseada no cartão da missão, ligada a progressoChecklist, alternarItem e podeConcluir (checklistObrigatorio.ts:22-60) e à tabela tarefa_checklist. Complementa a parte visual da etapa 6 (A-06); a gravação e a trava no banco vêm da RT-06.
- **Regra de negócio:** Item obrigatório pendente trava o Concluir. Marcar item é registro de execução, não gera ponto. Pontos só com tarefa.concluida.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros), Zapp (Minhas tarefas)
- **Depende de:** bloco RT-06, 171 (RT-08-09)
- **Pronto quando:** Teste de tela: com 1 obrigatório pendente o Concluir fica desabilitado e diz por quê; marcar libera; a barra mostra a % certa; tarefa sem checklist mostra o Concluir normal.
- **Itens do inventário:** I138, I190, I302

### 178. Pôr o resumo 'Checklist x/y' com mini barra no cartão da tarefa no quadro e na lista  `RT-08-16`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** parcial

No quadro e na lista o gestor vê de relance quanto falta em cada tarefa, sem abrir o painel. Hoje só o exemplo mostra 'Checklist feitos/total' (TarefasExemplo.tsx:112-128); o cartão real não mostra.

- **De (Task Gifts):** src/pages/MinhasMissoes.tsx:55-75 (texto 'Etapa N de M' e barra de progresso do cartão)
- **Para:** promo-tarefas src/components/tasks/shared/WorkItemCard.tsx
- **Como:** Levar para o WorkItemCard o mesmo resumo de progressoChecklist, com barra fina e aria-label 'Checklist 3 de 5', escondido quando a tarefa não tem checklist.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 177 (RT-08-15)
- **Pronto quando:** Teste em WorkItemCard.test.tsx: tarefa com 2/5 mostra '2/5' e barra a 40%; tarefa sem checklist não mostra nada.
- **Itens do inventário:** I190

### 179. Montar a escolha de responsável, observadores e coexecutores com a lista de quem já participa  `RT-08-17`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem cria ou delega vê quem já está na tarefa e em que papel (responsável, observador, coexecutor), e o seletor não oferece de novo quem já participa. Evita pessoa duplicada e deixa claro quem acompanha e quem executa.

- **De (Task Gifts):** src/components/manager/AtribuirQuestDialog.tsx:30-120 (filtro de quem ainda não participa, linha 37; lista de quem já recebeu); src/services/questsService.ts:181-202
- **Para:** promo-tarefas src/components/tasks/shared/new-task/ParticipantesBlock.tsx (novo), usando ContactCombobox.tsx e colaboracao.ts:17-46 (delegar)
- **Como:** Só a parte visual, por cima da etapa 7 (A-07), que cria tarefa_participantes, o campo Responsável e a gravação de tarefa.delegada (hoje nenhuma das duas coisas existe: não há tarefa_participantes no sql/ e o WorkItem não tem responsável). No NewTaskDialog e no painel: lista de quem já participa, com papel (responsável, observador, coexecutor) e botão remover, e o seletor (ContactCombobox) sem quem já está na tarefa, como em AtribuirQuestDialog.tsx:35-36. Feito depois da A-07.
- **Regra de negócio:** Tarefa para outra pessoa tem origem 'atribuida' e pontua. Para si é 'propria' e não pontua. Quem recebe não muda o prazo.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 171 (RT-08-09)
- **Pronto quando:** Teste de tela: quem já é observador ou coexecutor não aparece no seletor; a lista mostra cada pessoa com o seu papel; remover tira a pessoa da lista e ela volta ao seletor.
- **Itens do inventário:** I140, I202

### 180. Criar o indicador 'começou e não fechou' nos agregados de tarefa, com os testes do Task Gifts adaptados  `RT-08-18`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O gestor passa a ver quantas tarefas foram começadas no período e não fecharam. É o sinal de trabalho travado ou esquecido, que o tempo médio sozinho não mostra. A fonte é a tarefa, não a missão.

- **De (Task Gifts):** src/services/engagementReportsService.ts:112-135 (abandono = iniciadas menos concluídas, mínimo 0); src/test/engagementReportsService.test.ts:63-110
- **Para:** promo-tarefas src/hooks/tasks/workItemAggregates.ts (junto de kpis, 265-307) + src/hooks/tasks/__tests__/workItemAggregates.test.ts
- **Como:** Função pura iniciadasNaoConcluidas(items, inicio, fim): conta started_at no período sem completed_at até o fim, nunca negativo, nulo vira zero. Portar como casos novos as 3 ideias dos testes (negativo vira 0, nulo vira 0, só conta quem tem completed_at).
- **Regra de negócio:** Começou e não fechou = tarefas com started_at no período e sem completed_at até o fim dele. Nunca é negativo.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** bloco RT-00
- **Pronto quando:** Os 3 casos portados passam; a função aparece no snapshot de kpis; o vitest passa.
- **Itens do inventário:** I348, I162

### 181. Mostrar a taxa de conclusão por pessoa no resumo do time  `RT-08-19`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

O coordenador vê, por pessoa do time, quantas tarefas recebeu e quantas fechou no período (% de conclusão), ao lado de paradas e atrasadas. Isso ajuda a redistribuir trabalho antes de virar atraso. Ativar, arquivar e excluir missão não vem.

- **De (Task Gifts):** src/components/manager/QuestStatsModal.tsx:31,60-70 (taxa de conclusão e barra); src/components/manager/QuestsList.tsx:1-150
- **Para:** promo-tarefas resumo por pessoa da visão do time (A-34), src/hooks/tasks/workItemAggregates.ts + src/components/tasks/shared/TasksKpiStrip.tsx
- **Como:** Agregado taxaConclusaoPorPessoa: concluídas ÷ atribuídas no período, e 0 quando a pessoa não tem tarefa atribuída. Aparece numa linha por pessoa, com barra e aria-label, no resumo por pessoa da etapa 34 (A-34). Pré-requisito: o WorkItem do front ainda não traz responsável nem origem (workItem.types.ts:40 só tem created_by; a origem 'propria' ou 'atribuida' é calculada no banco, sql:546-559). A fonte de A-01/A-34 precisa expor esses campos para dar para tirar as tarefas 'propria' da conta. Não depende da RT-08-18.
- **Regra de negócio:** A taxa conta só tarefas atribuídas por outra pessoa. Tarefa criada para si não entra, como nos pontos.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 180 (RT-08-18)
- **Pronto quando:** Teste do agregado (0 atribuídas dá 0%; 3 de 4 dá 75%; 'propria' ignorada) e da tela (linha por pessoa com %).
- **Itens do inventário:** I306

### 182. Alimentar os painéis de SLA e de atrasos com 'começou e não fechou', conclusões por dia e tempo médio  `RT-08-20`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Os painéis de SLA e de atrasos ganham três leituras que o Task Gifts já calculava para missão: tarefas começadas e não fechadas, conclusões por dia e tempo médio até concluir. Não se cria painel novo, só métrica nos que o plano de 200 já prevê.

- **De (Task Gifts):** src/services/engagementReportsService.ts:216-237,250-256,297-350 (conclusões diárias, tempo médio, mais concluídas); src/hooks/useEngagementReports.ts:23,39
- **Para:** promo-tarefas painéis da etapa 192 (E-01) e da 193 (E-02), usando workItemAggregates.ts (formatLeadTime 301-307)
- **Como:** Expor nos dados dos painéis E-01/E-02 a função da RT-08-18, uma série diária de completed_at e o avgLeadTimeDays já existente, por sistema, quadro e time. Escolher a forma do gráfico pela regra de visualização do promo-tarefas.
- **Regra de negócio:** Métrica de gestão não mexe em ponto nem em penalidade.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 180 (RT-08-18)
- **Pronto quando:** Com uma base de teste, o painel E-01/E-02 mostra as 3 métricas iguais ao cálculo do teste unitário.
- **Itens do inventário:** I162

### 183. Garantir com teste que o link direto abre a tarefa mesmo quando o filtro a esconde  `RT-08-21`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** parcial

Quem clica num aviso ou numa busca com ?task=<id> cai sempre na tarefa certa, mesmo com um filtro que a esconderia. O código já faz isso: TasksModule.tsx:62,302-306 procura em hook.items, que vem antes do filtro (linha 90). Falta o teste que protege o comportamento.

- **De (Task Gifts):** src/test/buscaGlobalQuestDestacada.test.tsx:41-62
- **Para:** promo-tarefas src/components/tasks/__tests__/TasksModule.entrada.test.tsx
- **Como:** Um caso novo em TasksModule.entrada.test.tsx: filtro de status 'Concluídas' ativo na URL, mais ?task= de uma tarefa aberta. O painel abre com aquela tarefa, porque o itemDoLink procura em hook.items (TasksModule.tsx:302-305) e não na lista filtrada (linha 90). O caso 'fechar o painel apaga o parâmetro' não entra: já está coberto em WorkItemSheet.test.tsx:416 e 542.
- **Regra de negócio:** O link direto abre a tarefa se a pessoa tem permissão de vê-la, qualquer que seja o filtro ativo.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros), Zapp (avisos com link)
- **Depende de:** bloco RT-00
- **Pronto quando:** O caso do link com filtro passa no vitest e falha se o itemDoLink passar a procurar na lista filtrada (items) em vez de hook.items.
- **Itens do inventário:** I346

### 184. Gravar o rascunho da Nova tarefa no navegador com versão e validade de 7 dias, se o dono aprovar  `RT-08-22`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** decisão pendente do dono

Se aprovado na RT-08-01, o que a pessoa digitou na Nova tarefa volta ao reabrir, mesmo depois de fechar a aba, por até 7 dias. Rascunho de formato antigo é ignorado e criar a tarefa apaga o rascunho.

- **De (Task Gifts):** src/hooks/useDraftAutosave.ts:1-74; src/test/questBuilderRascunho149.test.tsx:44-119
- **Para:** promo-tarefas src/components/tasks/shared/new-task/rascunhoDaCaptura.ts + src/components/tasks/__tests__/NewTaskDialog.descarte.test.tsx
- **Como:** Trocar a variável em memória de rascunhoDaCaptura.ts por localStorage com chave tarefas-rascunho:v1:<sistema>:<usuário>, gravação 800 ms após a última mudança, try/catch para modo privado e o limite de 7 dias. Portar os 4 casos do teste: grava, retoma, descartar apaga, formato antigo ignorado, sucesso limpa.
- **Regra de negócio:** O rascunho é só local, por pessoa e sistema, e expira em 7 dias. Nunca cria tarefa sozinho.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 163 (RT-08-01)
- **Pronto quando:** Os 4 casos portados passam; os testes NewTaskDialog.* existentes continuam verdes; com localStorage bloqueado a tela abre sem erro. Se a decisão for (a), a etapa fecha como descartada.
- **Itens do inventário:** I137, I193, I304, I343

### 185. Registrar que as telas de tarefa usam os tokens do hospedeiro e que XP e moedas só aparecem no extrato  `RT-08-23`

**Tipo:** documentar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

As telas de tarefa aparecem com as cores do Task Gifts sem mudar nada, porque usam os mesmos nomes de classe do shadcn. As cores de XP, moedas e sequência ficam só no extrato de pontos do Task Gifts, e as telas de tarefa continuam neutras em qualquer sistema.

- **De (Task Gifts):** DESIGN_SYSTEM_REPORT.md:90-172 (tokens HSL), 165-167 (--xp, --coins, --streak), 348-359; PADROES_LAYOUT_UX.md:97-343
- **Para:** promo-tarefas README.md:50 (contrato do hospedeiro) + Task Gifts extrato de pontos (RT-04)
- **Como:** Uma linha no contrato do hospedeiro do README dizendo que o promo-tarefas não usa tokens de jogo, e nota na RT-04 para o extrato usar --xp e --coins. Conferir com a busca que nenhum arquivo de src/components/tasks usa xp, coins ou streak como classe.
- **Regra de negócio:** Tela de tarefa não mostra cor nem ícone de pontos. Pontos só no extrato do Task Gifts.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros), Task Gifts
- **Depende de:** bloco RT-04
- **Pronto quando:** O README traz a regra; a busca em src/components/tasks por --xp|--coins|--streak não acha nada.
- **Itens do inventário:** I231

### 186. Conferir foco visível e redução de movimento nas telas novas de tarefa  `RT-08-24`

**Tipo:** verificar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem navega só pelo teclado vê onde está, e quem pede menos movimento não vê animação no assistente, no editor de checklist, no arrasto nem na barra de progresso. O CSS global vem do sistema hospedeiro. O promo-tarefas só precisa não quebrar isso.

- **De (Task Gifts):** PADROES_LAYOUT_UX.md:967-1002 (anel de foco), 1141-1156 (prefers-reduced-motion)
- **Para:** promo-tarefas src/components/tasks/__tests__/movimentoEContraste.test.tsx
- **Como:** Estender movimentoEContraste.test.tsx para os componentes das RT-08-12, 13, 15 e 16: com useReducedMotion verdadeiro não há transição, e todo controle focável tem a classe de anel de foco (focus-visible:ring).
- **Regra de negócio:** Toda tela de tarefa respeita prefers-reduced-motion e mostra foco visível.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros)
- **Depende de:** 174 (RT-08-12), 144 (RT-06-18), 177 (RT-08-15), 178 (RT-08-16)
- **Pronto quando:** Os casos novos passam; a navegação por Tab no assistente percorre todos os campos na ordem certa.
- **Itens do inventário:** I233

### 187. Publicar a versão do promo-tarefas com as telas novas e levá-la aos sistemas pelo vendor-sync  `RT-08-25`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Assistente de modelo, editor de checklist, checklist no painel, resumo no cartão, participantes e as métricas novas chegam juntos a todos os sistemas, na mesma versão e com a trava de hash. Nenhum sistema fica com tela diferente.

- **De (Task Gifts):** nenhuma
- **Para:** promo-tarefas package.json/CHANGELOG + vendor-sync nos sistemas hospedeiros
- **Como:** Subir a versão menor (0.16.0 ou a próxima livre), registrar no CHANGELOG as entregas RT-08 e rodar o vendor-sync conforme o processo da RT-13.
- **Regra de negócio:** Tela de tarefa vem só do promo-tarefas, nunca copiada à mão em um sistema.
- **Sistemas beneficiados:** promo-tarefas (todos os sistemas hospedeiros), Zapp, Task Gifts
- **Depende de:** 174 (RT-08-12), 144 (RT-06-18), 177 (RT-08-15), 178 (RT-08-16), 179 (RT-08-17), 181 (RT-08-19), 182 (RT-08-20), 183 (RT-08-21), 186 (RT-08-24), bloco RT-13
- **Pronto quando:** A tag da versão existe; o vendor-sync de cada sistema passa na conferência de hash; o build de cada hospedeiro passa.

### 188. Verificar que o Task Gifts não tem mais tela nem código de criar ou concluir tarefa  `RT-08-26`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

É a prova final de que o reaproveitamento foi para o promo-tarefas e de que o Task Gifts ficou só como camada de pontos (DD-88). O Quest Builder segue só para missão, e o passo 'N tarefas do tipo X' fica com a RT-11.

- **De (Task Gifts):** src/hooks/usePositions.ts; src/services/positionsService.ts; src/contexts/GamificationContext.tsx; src/components/ui/micro-quest-card.tsx; src/components/onboarding/tours/dashboardTour.ts
- **Para:** Task Gifts (verificação no CI) + doc do ecossistema
- **Como:** Rodar no CI uma busca que falha se reaparecerem createTaskScore, getTaskScores, getMyTaskScores, completeTaskScore, applyPenalty, getUserTaskStats, useGamification ou micro-quest em src/, fora src/integrations/supabase/types.ts. task_scores fica fora da busca até a etapa que retira a tabela: highPotentialService.ts:178 ainda lê essa tabela, e bossAutoHooks.ts:4 e cardPackTriggers.ts:5,68 a citam. Registrar o resultado e o commit no doc do ecossistema.
- **Regra de negócio:** O Task Gifts não cria, não conclui e não pontua tarefa por conta própria. Só lê tarefa.concluida, cancelada e reaberta.
- **Sistemas beneficiados:** Task Gifts
- **Depende de:** 296 (RT-13-24), 87 (RT-04-03), 165 (RT-08-03), 167 (RT-08-05), 168 (RT-08-06), 170 (RT-08-08)
- **Pronto quando:** A verificação no CI, com a lista de nomes acima e o arquivo de tipos gerados fora da busca, está verde no main. O doc do ecossistema registra o commit e a data.


---

## Bloco RT-09 — Avisos de tarefa pela central de avisos do Zapp (DD-80) e no celular

_Efeito no negócio: a pessoa fica sabendo na hora quando recebe tarefa e quando ganha ou perde pontos por ela, sem aviso duplicado. 'Tarefa atribuída a você' sai do promo-tarefas a partir de tarefa.criada (etapa 29 A-29), substituindo o aviso 'nova quest atribuída'. 'Você ganhou X pontos pela tarefa' e 'você ganhou N cartas por entregar no prazo' saem do Task Gifts ao creditar, pelo Zapp. Reaproveitar do push-outbox-dispatcher a preferência por tipo, horário de silêncio e aparelho desativado. Rótulos de tarefa nas preferências de aviso de jogo. Descartar o aviso antigo de quest, seu destino de clique e seu teste._

### 189. Fechar com o dono quem manda cada aviso de tarefa e quem entrega  `RT-09-01`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Sem essa decisao, a mesma tarefa pode gerar dois avisos (um do sistema dono, outro do Task Gifts) ou nenhum. A etapa fecha tres pontos com o dono: (1) a DD-80, ainda pendente, vira 'o Zapp entrega todos os avisos, cada sistema so gera'; (2) 'Tarefa atribuida a voce' e gerado pelo promo-tarefas no sistema dono da tarefa; (3) 'Voce ganhou/perdeu X pontos' e 'Voce ganhou N cartas' sao gerados pelo Task Gifts so quando ele credita o evento.

- **De (Task Gifts):** src/services/questsService.ts:191-199 e 262-275; src/services/notificationsService.ts:131-139 (o modelo de hoje: o Task Gifts avisa atribuicao e conclusao de missao pelo proprio sino)
- **Para:** doc do ecossistema (registro de decisoes, DD-80) + promo-tarefas README/contratos/registro.json (nota de dono do aviso)
- **Como:** Registrar a decisao na DD-80 e uma tabela 'tipo de aviso -> quem gera -> quem entrega -> chave anti-duplicata' no README do promo-tarefas. Nada de codigo; e o insumo das etapas RT-09-02 a RT-09-09.
- **Regra de negócio:** Cada aviso tem um unico gerador. O Zapp so entrega. Tarefa criada para si mesma nao gera aviso de atribuicao nem de pontos (regra aprovada: sem ponto nem penalidade).
- **Sistemas beneficiados:** Zapp Web V2, promo-tarefas, Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** DD-80 marcada como decidida no registro de decisoes com o texto acima; tabela de 'quem gera cada aviso de tarefa' publicada no README do promo-tarefas e aprovada pelo dono.
- **Itens do inventário:** I299, I121

### 190. Criar o contrato unico de pedido de aviso de tarefa ao Zapp, com chave anti-duplicata  `RT-09-02`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Todo aviso de tarefa chega ao Zapp no mesmo formato, venha do sistema dono ou do Task Gifts. Se o mesmo aviso for pedido duas vezes (reenvio, robo rodando de novo), a pessoa recebe uma vez so.

- **De (Task Gifts):** supabase/migrations/20260728112123_ea25bb13-aa3c-4f75-9892-c58e2785e70b.sql:10, 39-68 (enqueue_push com dedupe_key UNIQUE e ON CONFLICT DO NOTHING)
- **Para:** promo-tarefas contratos/eventos/aviso.tarefa.solicitado/v1.json + contratos/registro.json (destino Zapp_Web_V2; geradores promo-tarefas e Task_Gifts_V2)
- **Como:** Não recriar a anti-duplicata: o barramento do promo-tarefas já a tem (public.publicar exige chave_negocio e ignora repetido, sql/promo_eventos_modelo.sql:73-74 e 180-203; a evento_inbox do Zapp grava sem duplicar). A etapa só cria o schema do pedido de aviso (destinatário colaborador do DP V3, tipo tarefa_atribuida ou tarefa_pontos, título, texto, link 'Abrir no sistema', urgente sim/não) e o registra em contratos/registro.json com chave_negocio obrigatória, destino Zapp_Web_V2 e geradores promo-tarefas e Task_Gifts_V2. Não existe tipo 'tarefa_cartas' separado: as cartas vão dentro de tarefa_pontos (RT-09-07). Nada do push_outbox, do enqueue_push nem do Web Push do Task Gifts é copiado.
- **Regra de negócio:** Chave de negocio obrigatoria em todo aviso; aviso repetido com a mesma chave e ignorado sem erro.
- **Sistemas beneficiados:** Zapp Web V2, promo-tarefas, Task Gifts V2
- **Depende de:** 189 (RT-09-01), bloco RT-02
- **Pronto quando:** Schema v1 publicado e registrado em contratos/registro.json; teste de contrato em edge/testes recusa pedido sem chave_negocio e aceita os tipos tarefa_atribuida e tarefa_pontos; o mesmo pedido publicado 3 vezes gera 1 linha na outbox e 1 aviso no ambiente de teste do Zapp.
- **Itens do inventário:** I59

### 191. Levar a preferencia por tipo e o horario de silencio para os avisos de tarefa  `RT-09-03`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A pessoa pode desligar um tipo de aviso de tarefa (ex.: so quer saber de prazo, nao de atribuicao) e nao recebe aviso no horario de silencio: ele sai quando a janela acaba, em vez de se perder. Complementa a etapa 29 (A-29), que pede preferencias por tipo e 'fora do expediente vai para a proxima hora util', com as tres regras ja testadas no Task Gifts.

- **De (Task Gifts):** supabase/functions/push-outbox-dispatcher/index.ts:59-73 e 75-88, 183-197; supabase/migrations/20260723152047_aaa00e2a-9036-4708-b6d2-731cd5c2eced.sql:2-14 (user_wants_push_notification); supabase/migrations/20261229000000_janela_de_silencio_dos_avisos.sql:32 (push_quiet_hours_until)
- **Para:** promo-tarefas sql/promo_tarefas_modelo.sql (preferência por tipo dos avisos de tarefa, na tarefa_notificacoes da etapa 29 A-29) + Zapp Web V2, entregador de avisos (janela de silêncio por pessoa, válida para aviso vindo de qualquer sistema)
- **Como:** Preferência por tipo fica no gerador, como no enqueue_push do Task Gifts: na tarefa_notificacoes, tipo desligado vira linha 'pulada' com motivo; se a leitura da preferência falhar, o aviso sai (preferência não pode virar perda de aviso); sem preferência gravada, tudo ligado. A janela de silêncio fica no Zapp, que entrega: um só horário por pessoa para avisos de qualquer sistema. Aviso dentro da janela fica 'adiado' com adiar_ate, sem contar tentativa, e volta para a fila quando vence. Aviso marcado urgente no contrato RT-09-02 fura a janela. Se a leitura da janela falhar, o aviso é entregue.
- **Regra de negócio:** Silencio adia, nunca descarta; adiar nao gasta tentativa; tipo desligado registra o motivo; aviso urgente fura o silencio (A-29); sem preferencia gravada = tudo ligado.
- **Sistemas beneficiados:** promo-tarefas, Zapp Web V2, todos os sistemas que usam promo-tarefas
- **Depende de:** 190 (RT-09-02)
- **Pronto quando:** Teste de banco no promo-tarefas: tipo desligado gera linha 'pulada' com motivo; falha simulada na leitura da preferência envia o aviso. No ambiente de teste do Zapp, com silêncio das 20h às 08h: um aviso de tarefa atribuída e um aviso de pontos do Task Gifts recebidos às 22h ficam 'adiados' até 08h e saem com tentativas = 0; aviso urgente às 22h sai na hora.
- **Itens do inventário:** I59

### 192. Desativar aparelho morto e tentar 3 vezes com espera na entrega do celular  `RT-09-04`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

O aviso de tarefa no celular nao fica tentando sem fim num aparelho trocado ou desinstalado, e uma falha passageira nao faz a pessoa perder o aviso. Hoje o promo-tarefas guarda lembrar_em/avisado_em mas nada entrega.

- **De (Task Gifts):** supabase/functions/push-outbox-dispatcher/index.ts:12, 44-51, 90-100, 139-147, 149-159, 216-244
- **Para:** Zapp Web V2 entregador de avisos (canal celular) via especificacao no promo-tarefas edge/testes (teste de contrato) e doc do ecossistema (DD-80)
- **Como:** Passar ao entregador do Zapp as regras do dispatcher: pegar a fila de forma segura contra disputa (claim atomico), aparelho que responde 404/410 e desativado sozinho com motivo, ate 3 tentativas com espera crescente (400 ms a 5 s), erro 4xx definitivo nao repete, esgotou -> 'falhou' com o erro. So as regras; o Web Push do Task Gifts nao vai.
- **Regra de negócio:** Aparelho morto (404/410) desativado automaticamente; maximo de 3 tentativas; erro definitivo nao repete; sem aparelho ativo o aviso fica so na central (sino) do Zapp.
- **Sistemas beneficiados:** Zapp Web V2, promo-tarefas
- **Depende de:** 190 (RT-09-02), 191 (RT-09-03)
- **Pronto quando:** No ambiente de teste do Zapp: aparelho que devolve 410 fica desativado apos 1 envio; erro 503 repetido gera 3 tentativas e status 'falhou'; dois entregadores rodando juntos nao enviam o mesmo aviso duas vezes.
- **Itens do inventário:** I59

### 193. Gerar 'Tarefa atribuida a voce' no promo-tarefas ao criar e ao trocar o responsavel  `RT-09-05`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Quem recebe uma tarefa, ou passa a ser o responsavel por delegacao, fica sabendo na hora no Zapp, com titulo, prazo e 'Abrir no sistema'. Fecha a lacuna L20 do promo-tarefas e substitui o aviso 'nova quest atribuida' do Task Gifts para o que e tarefa. Hoje tarefa.criada so vai para o historico (sql:646) e so e publicada para fora em UPDATE (sql:657); a delegacao gera tarefa.delegada sem aviso.

- **De (Task Gifts):** src/services/questsService.ts:181-202 (assignQuest avisa na hora da atribuicao); src/services/notificationsService.ts:131-139
- **Para:** promo-tarefas sql/promo_tarefas_modelo.sql (gatilho tarefas_registrar_evento :636-660 e tarefa_notificacoes da etapa 29 A-29) + src/hooks/tasks/colaboracao.ts:39
- **Como:** No insert (tarefa.criada) e na mudanca de responsavel_id (inclusive delegacao), gravar tarefa_notificacoes tipo 'atribuida' para o novo responsavel e pedir o aviso pelo contrato RT-09-02 com chave atribuida:{tarefa}:{responsavel}:v{versao}. Pular quando o responsavel e quem fez a acao.
- **Regra de negócio:** Tarefa criada ou delegada para si mesmo nao gera aviso; um aviso por responsavel por versao; aviso cai na regua de silencio de RT-09-03.
- **Sistemas beneficiados:** promo-tarefas, Zapp Web V2, todos os sistemas que usam promo-tarefas
- **Depende de:** 190 (RT-09-02), 191 (RT-09-03)
- **Pronto quando:** Teste de banco: A cria tarefa para B -> 1 aviso a B; A cria para si -> 0 avisos; B delega para C -> 1 aviso a C e nenhum a B; o mesmo insert reprocessado nao duplica; etapa 29 (A-29) marca 'atribuida' como feita.
- **Itens do inventário:** I121, I299

### 194. Avisar 'voce ganhou ou perdeu X pontos pela tarefa' quando o Task Gifts credita o evento  `RT-09-06`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A pessoa vê na hora, no Zapp, quanto ganhou ao entregar a tarefa ou quanto perdeu por atraso. Se o crédito for estornado (tarefa reaberta ou cancelada), recebe um novo aviso de estorno; o aviso anterior não é apagado. O retorno imediato era uma boa ideia, mas nunca funcionou porque nascia no clique da tela antiga; agora nasce quando o crédito é lançado.

- **De (Task Gifts):** src/hooks/usePositions.ts:181-189 (aviso '+X XP' e 'penalidade de -X XP', morto); src/services/questsService.ts:262-275 (aviso de conclusao com XP e moedas)
- **Para:** Task Gifts camada de pontos (consumidor de tarefa.concluida, tarefa.atrasada, tarefa.cancelada e tarefa.reaberta de RT-03) -> pedido de aviso ao Zapp (contrato RT-09-02); exibição também no Zapp 'Minhas tarefas' (etapa 37 A-37)
- **Como:** Ao gravar o lançamento na caixa de entrada de pontos, pedir 1 aviso tipo tarefa_pontos com o texto 'Você ganhou X pontos pela tarefa {título}' ou 'Você perdeu X pontos por atraso na tarefa {título}'. Reabertura ou cancelamento gera 'pontos estornados'. Chave do aviso = 'pontos:' + chave_negocio do evento que gerou o lançamento (tarefa:{id}:v{versao} na conclusão, tarefa:{id}:atraso:{dia} no atraso). Respeitar a preferência do tipo antes de pedir.
- **Regra de negócio:** Um aviso por lancamento de pontos; tarefa propria nao gera ponto, logo nao gera aviso; estorno avisa o estorno, nao apaga o aviso anterior.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** bloco RT-03, bloco RT-04, 190 (RT-09-02)
- **Pronto quando:** Teste do consumidor: tarefa.concluida no prazo gera 1 pedido de aviso com o valor creditado; atraso gera aviso de perda com o valor debitado; o mesmo evento entregue 3 vezes gera 1 aviso; tarefa propria gera 0.
- **Itens do inventário:** I180, I299

### 195. Juntar o aviso de cartas por tarefa no prazo ao aviso de pontos, sem duplicar  `RT-09-07`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quando a mesma tarefa entregue no prazo da pontos e um pacote de cartas, a pessoa recebe um aviso so ('Voce ganhou X pontos e N cartas por entregar sua tarefa no prazo'), e nao dois. Hoje o aviso de cartas de origem tarefa existe mas nunca disparou (0 fichas).

- **De (Task Gifts):** supabase/migrations/20260728123409_4e17cc5d-17dd-48c2-9a38-0cfd300ab2ad.sql:1-25 (texto em :13, enqueue_push em :26-34); src/lib/cardPackNotifications.ts:37
- **Para:** Task Gifts camada de pontos (avisos de premio) + migracao que ajusta public.card_pack_notify
- **Como:** Reaproveitar o texto 'por entregar sua tarefa no prazo'. Para pacote de origem 'task', card_pack_notify deixa de chamar enqueue_push; o prêmio entra no mesmo pedido de RT-09-06, montado na mesma transação do crédito de pontos e com a mesma chave ('pontos:' + chave_negocio do tarefa.concluida). Assim o pedido já sai com pontos e cartas, e não é descartado como repetido. As outras origens (trilha, sequência, missão) seguem como estão.
- **Regra de negócio:** Uma tarefa = um aviso de premio, mesmo com pontos e cartas; cartas so por entrega no prazo; respeita a preferencia 'Pacotes de cartas'.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** 194 (RT-09-06), bloco RT-10
- **Pronto quando:** Teste de banco: pacote de origem 'task' nao cria linha em push_outbox; concluir tarefa no prazo que gera pontos e pacote produz 1 aviso com os dois valores; pacote de origem 'training' continua gerando o aviso antigo.
- **Itens do inventário:** I309

### 196. Decidir com o dono o efeito da prorrogação de prazo sobre o débito já lançado  `RT-09-08`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Responde: se o chefe dá mais 3 dias a uma tarefa que já está 2 dias atrasada, os 2 débitos ficam ou são devolvidos? Isso impede a prorrogação de virar borracha de penalidade e mantém o chefe responsável pelo que aprova.

- **De (Task Gifts):** nenhuma (task_scores.deadline_at era fixo: supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81)
- **Para:** doc do ecossistema (regra de penalidade)
- **Como:** Levar duas opções com exemplo em pontos: o débito já lançado fica e só para de contar; ou é devolvido, desde que a prorrogação venha com motivo e fique no extrato e na trilha de auditoria.
- **Regra de negócio:** Proposta: débito já lançado fica; a prorrogação só impede débitos futuros; o motivo aparece no extrato.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** 85 (RT-04-01)
- **Pronto quando:** Decisão registrada com exemplo em pontos e aprovada pelo dono.
- **Itens do inventário:** NOVO-16

### 197. Descartar o aviso 'nova quest atribuida', o destino de clique dele e os testes  `RT-09-09`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Tira do Task Gifts o aviso de atribuicao que concorre com o novo 'Tarefa atribuida a voce' e que tem defeito: o clique leva para /estatisticas em vez de /minhas-missoes. Assim a pessoa nao recebe dois avisos parecidos para a mesma coisa.

- **De (Task Gifts):** src/services/notificationsService.ts:131-139; src/services/questsService.ts:191-199; src/lib/notificationUrl.ts:38 e 116; src/test/notificationsService.test.ts:201-205; src/test/destaqueNotificacao174.test.tsx:64
- **Para:** nenhum (remocao no Task Gifts; aviso de tarefa passa a sair do promo-tarefas via Zapp)
- **Como:** Apagar notifyQuestAssigned e a chamada em assignQuest, a entrada quest em notificationUrl (rota e chave de destaque) e os dois casos de teste. O aviso de missao concluida (questsService.ts:262-275) fica enquanto as missoes existirem (RT-11), sem uso para tarefa. Motivo: aviso de tarefa e do dono da tarefa (DD-80) e a RLS de notifications ja impede notificar terceiros pelo navegador (U30).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 193 (RT-09-05), bloco RT-11
- **Pronto quando:** grep por notifyQuestAssigned e por 'quest: "/estatisticas"' no Task Gifts retorna 0; AtribuirQuestDialog continua atribuindo sem erro; suite de testes verde.
- **Itens do inventário:** I205, I350, I121

### 198. Verificar ponta a ponta: um aviso certo por fato, no sino e no celular, sem duplicata  `RT-09-10`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Prova para o dono que a pessoa fica sabendo na hora de tarefa recebida e de pontos ganhos ou perdidos, uma vez so, respeitando o que ela escolheu. Fecha o bloco e libera a marcacao de 'notificacoes' na etapa 29 (A-29) e o uso pela regua de prazo da etapa 30 (A-30).

- **De (Task Gifts):** nenhuma
- **Para:** promo-tarefas edge/testes + host-teste (roteiro de ensaio) e ambiente de homologacao do Zapp e do Task Gifts
- **Como:** Roteiro automatizado: criar tarefa para B; criar para si; delegar para C; concluir no prazo com pontos e cartas; atrasar; reenviar cada evento 3 vezes; ligar silencio 20h-08h; desligar um tipo; simular aparelho 410. Conferir contagem de avisos por pessoa e tipo.
- **Regra de negócio:** Cada fato gera no maximo um aviso por pessoa; tarefa propria nao gera aviso de atribuicao nem de pontos.
- **Sistemas beneficiados:** promo-tarefas, Zapp Web V2, Task Gifts V2
- **Depende de:** 192 (RT-09-04), 193 (RT-09-05), 195 (RT-09-07), 224 (RT-10-26), 197 (RT-09-09)
- **Pronto quando:** Resultado do roteiro: B=1 atribuida, C=1 atribuida, tarefa propria=0, conclusao no prazo=1 aviso com pontos e cartas, atraso=1 aviso de perda, reenvios=0 extras, aviso das 22h saiu as 08h, tipo desligado=0, aparelho 410 desativado; nenhum aviso 'quest' gerado.
- **Itens do inventário:** I59, I121, I180, I299, I309, I113, I205, I350


---

## Bloco RT-10 — Jogos e indicadores do Task Gifts que consomem tarefa concluída (guerra, chefão, cartas, bingo, raspadinha, ranking, potencial, competência)

_Efeito no negócio: as telas que hoje prometem prêmio por tarefa passam a cumprir a promessa, alimentadas pelo crédito aceito. Religar cada gancho ao evento em vez da tabela task_scores: guerra de departamentos (tarefa_concluida peso 10, no prazo 5, corrigindo o status errado 'completed' e 'atraso desconhecido não dá bônus'), chefão (10 de dano por tarefa no prazo, uma vez, e planejador trocando 1,2 tarefa/pessoa/dia pela média real), pacote de 3 cartas por tarefa no prazo sem retrabalho, raspadinha com origem tarefa (se o dono quiser), casas de tarefa do bingo contando pelo extrato, ranking por tarefa lendo o extrato (sai o leaderboard_cache). Indicadores: % entrega no prazo do índice de alto potencial e sucessão, competência 'resolução de problemas', sinal de desengajamento do churn, contexto do coach de IA e trilhas. Escrever cada regra como função pura com simulação de centenas de cenários conferida contra o SQL, decidir o combo (RT-00) e revisar os textos de tela._

### 199. Levar ao dono a ficha de decisões dos jogos por tarefa  `RT-10-01`

**Tipo:** decidir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Antes de religar qualquer jogo, o dono responde numa folha só: o combo (até 3x) multiplica o dano de tarefa? Mantém 10/5 na guerra, 3 cartas e 10 de dano? Quer raspadinha por tarefa? Prêmio de jogo é estornado quando a tarefa é reaberta, ou só não se repete? Enquanto não ligar, as telas escondem a menção a tarefa ou continuam como estão? Sem essas respostas os jogos seriam montados com números chutados.

- **De (Task Gifts):** src/lib/bossBattle.ts:33-37 (dano 10, combo até 3x); src/test/bossBattle.simulation.test.ts:66-72; src/components/war/DepartmentWarConfigDialog.tsx:57-61 (pesos 10/5); src/lib/cardPackTriggers.ts:66-92 (3 cartas); supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:249-253 (raspadinha 'task' só pelo servidor)
- **Para:** doc do ecossistema: ficha DEC de jogos por tarefa (anexada ao RT-00)
- **Como:** Ficha com 5 perguntas fechadas, valor atual e recomendação: combo não multiplica tarefa (evita farm), manter 10/5, 3 cartas e 10 de dano, raspadinha só se o dono pedir, prêmio uma vez por tarefa e sem estorno, esconder a menção a tarefa até ligar.
- **Regra de negócio:** Nenhum número de jogo por tarefa entra em produção sem a resposta do dono registrada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** Ficha respondida e arquivada com data, com as 5 respostas (combo, pesos, cartas/dano, raspadinha, estorno/esconder textos), e citada pelas etapas RT-10-07 a RT-10-11.
- **Itens do inventário:** I356, I108, I311, I374, I310, I313

### 200. Definir por escrito o que é 'tarefa que vale para jogo'  `RT-10-02`

**Tipo:** documentar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Uma definição única que todos os jogos e indicadores vão usar, para que guerra, chefão, cartas, bingo e ranking nunca discordem entre si: só conta o crédito aceito pela camada de pontos (C-02), nunca a tarefa bruta nem um pedido vindo do navegador.

- **De (Task Gifts):** src/lib/bossAutoHooks.ts:1-22,133-150; src/lib/cardPackTriggers.ts:1-22,83-92 (regra 'só a transição real premia', chave fixa); supabase/migrations/20260728125833_b6b2c15a-1960-4e13-9c2a-0cdff052ea01.sql:90,188-189 (forja do dano)
- **Para:** Task Gifts camada de pontos: docs/jogos-por-tarefa.md + doc do ecossistema (consumidores de tarefa.concluida)
- **Como:** Fica escrito: (1) vale para jogo = crédito aceito com origem 'regra' ou 'atribuida'; 'propria' ou sem origem não conta; (2) no prazo = atraso_horas_uteis presente e igual a 0; sem esse campo o atraso é desconhecido e não dá bônus; (3) sem retrabalho = nenhuma tarefa.reaberta da mesma tarefa antes desta conclusão; (4) a caixa de entrada evita duplicata pela versão (tarefa:{sistema}:{id}:v{versao}) e o prêmio de jogo sai uma vez por tarefa (chave {jogo}:tarefa:{sistema}:{id}).
- **Regra de negócio:** Prêmio e indicador por tarefa só nascem do crédito aceito no servidor. Tarefa criada para si mesma não rende jogo. Atraso desconhecido não conta como 'no prazo'.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 199 (RT-10-01), bloco RT-02, bloco RT-03
- **Pronto quando:** Documento publicado com as 4 definições e um exemplo resolvido de cada (própria, sem prazo, reaberta, repetida). As etapas RT-10-03 a RT-10-24 citam esse documento.
- **Itens do inventário:** I44, I357, I283

### 201. Escrever a regra de jogo por tarefa como função pura  `RT-10-03`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Uma única função, sem banco, recebe o crédito aceito e o histórico da tarefa (reaberturas, prêmios já dados) e devolve a lista de efeitos: ponto na guerra (concluída e no prazo), golpe no chefão, pacote de cartas e, se ligada, raspadinha. Hoje há três espelhos separados presos à tabela task_scores, e um deles copia o erro do 'completed'.

- **De (Task Gifts):** src/lib/cardPackTriggers.ts:66-92 (evaluateTaskScorePack); src/lib/bossAutoHooks.ts:122-150 (evaluateTaskScoreDamage); src/lib/warAutoHooks.ts:153-172 (ramo task_score, com o defeito)
- **Para:** task_gifts_v2/src/lib/jogosTarefa/efeitosDeJogo.ts (novo)
- **Como:** Aproveita o desenho dos espelhos (transição real, chave determinística, multiplicador limitado) e troca a entrada: em vez de status/is_late/rework_count, usa origem, atraso_horas_uteis, contagem de reaberturas e versao_dono. Os valores (10/5, 10 de dano, 3 cartas) vêm de uma tabela de configuração preenchida com a ficha do RT-10-01.
- **Regra de negócio:** Guerra: +1 'tarefa_concluida' por crédito aceito; +1 'tarefa_no_prazo' só com atraso 0 conhecido. Chefão e cartas: só no prazo e sem retrabalho, uma vez por tarefa. Própria: nenhum efeito.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 200 (RT-10-02)
- **Pronto quando:** efeitosDeJogo.ts exporta avaliarEfeitosDeJogo(credito, historico) sem importar supabase. Os testes unitários dos 4 casos do RT-10-02 passam. Nenhuma referência a task_scores ou 'completed'.
- **Itens do inventário:** I44, I357, I107, I109, I112, I211, I212, I213

### 202. Simular centenas de cenários da regra de jogo com semente fixa  `RT-10-04`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Uma bateria de pelo menos 600 cenários sorteados (origem, atraso presente/ausente/positivo, reaberturas, eventos repetidos e fora de ordem, chefão vencido ou inexistente) confere as invariantes: nunca dois prêmios para a mesma tarefa, própria nunca rende, atraso desconhecido nunca dá bônus e o multiplicador nunca passa do teto.

- **De (Task Gifts):** src/test/bossAutoHooks.simulation.test.ts; src/test/cardPackNotifications.simulation.test.ts; src/test/cardPackTriggers.simulation.test.ts (sorteio com semente fixa, laços de transição e repetição)
- **Para:** task_gifts_v2/src/test/jogosTarefa.simulation.test.ts (novo) + task_gifts_v2/src/test/fixtures/jogosTarefa.cenarios.json (gerado)
- **Como:** Copia o padrão de sorteio com semente fixa e os laços de transição/repetição dos testes de chefão e cartas, troca a geração de linhas de task_scores por eventos tarefa.concluida/reaberta v2 e grava os cenários e resultados esperados em JSON, para o banco ser conferido com os mesmos casos (RT-10-06).
- **Regra de negócio:** As invariantes do RT-10-02 valem em qualquer ordem de chegada dos eventos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 201 (RT-10-03), bloco RT-12
- **Pronto quando:** vitest roda os 600+ cenários em menos de 5 s, todos verdes. O JSON de cenários fica versionado. Uma mutação proposital (aceitar 'propria') derruba o teste.
- **Itens do inventário:** I44, I357

### 203. Apagar o espelho e o teste da guerra que aprovam o status 'completed'  `RT-10-05`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O teste atual passa justamente porque espera o valor que não existe no banco, e com isso esconde que a guerra nunca contou uma tarefa. Ele é apagado para ninguém mais tomá-lo como prova de que a guerra funciona.

- **De (Task Gifts):** src/lib/warAutoHooks.ts:150-172 (ramo task_score, exige 'completed' na :154); src/test/warAutoHooks.simulation.test.ts:44-50 e :169-184; src/test/departmentWarAdminService.test.ts:326-329; src/test/departmentWarConfig.simulation.test.ts:66,123-131,300
- **Para:** nenhum (o ramo sai de warAutoHooks.ts; a regra passa a viver em src/lib/jogosTarefa/efeitosDeJogo.ts)
- **Como:** Remover o case 'task_score' de deriveWarIntents e os casos de teste que sorteiam 'completed'/'in_progress'. Os testes de configuração da guerra continuam (só salvam a métrica), com um comentário apontando para a nova fonte. O dono é avisado de que a métrica 'Tarefa concluída' esteve sempre zerada até agora.
- **Regra de negócio:** Teste que confirma um defeito não serve de garantia.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 201 (RT-10-03)
- **Pronto quando:** grep por "'completed'" em src/lib/warAutoHooks.ts e src/test/warAutoHooks.simulation.test.ts não acha nada. A suíte inteira passa. O aviso ao dono fica registrado na ficha do RT-10-01.
- **Itens do inventário:** I45, I366, I107, I284

### 204. Conferir a regra de jogo no banco com os mesmos cenários da simulação  `RT-10-06`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

A mesma regra é escrita em SQL (o servidor é quem concede) e roda em Postgres descartável contra os cenários gravados pela simulação. Se o SQL e a função TypeScript discordarem em um caso, o teste falha. Foi assim que o defeito do 'completed' teria sido pego.

- **De (Task Gifts):** scripts/db-tests/forjas-criticas.sql:255-300 (formato de teste de banco descartável); padrão do promo-tarefas edge/testes/ponte.test.ts (mesma conta conferida no banco)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_jogos_tarefa_efeitos.sql (função jogos_tarefa_efeitos) + task_gifts_v2/scripts/db-tests/jogos-tarefa.sql (novo)
- **Como:** Criar a função SQL jogos_tarefa_efeitos(credito jsonb, historico jsonb) RETURNS jsonb, sem efeito colateral. O script de teste carrega jogosTarefa.cenarios.json, chama a função em cada caso e compara com o esperado, no mesmo formato de scripts/db-tests.
- **Regra de negócio:** Função pura e SQL dão o mesmo resultado em 100% dos cenários.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 202 (RT-10-04), bloco RT-12
- **Pronto quando:** scripts/db-tests/jogos-tarefa.sql roda no banco descartável e mostra 0 divergências nos 600+ cenários. Uma divergência proposital faz o script sair com erro.
- **Itens do inventário:** I357, I44

### 205. Ligar a guerra de departamentos ao crédito aceito e apagar o gatilho morto  `RT-10-07`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A guerra passa a receber de fato os pontos que a tela promete: cada tarefa de regra ou atribuída concluída soma 'tarefa_concluida' (peso sugerido 10) e, com atraso 0 conhecido, 'tarefa_no_prazo' (peso 5). Hoje nada chega, porque o gatilho compara o status com 'completed', valor que não existe na lista.

- **De (Task Gifts):** supabase/migrations/20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:73-101 (war_hook_task_scores, condição 'completed' na :83); 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-26 (gatilho recriado); src/components/war/DepartmentWarConfigDialog.tsx:57-61
- **Para:** task_gifts_v2/supabase/migrations/<nova>_jogos_consomem_credito_tarefa.sql (consumidor do crédito aceito chama ingest_war_event)
- **Como:** No ponto em que o crédito é aceito (RT-03/C-02), chamar jogos_tarefa_efeitos e, para cada efeito de guerra, ingest_war_event(colaborador, métrica, 1, 'guerra:tarefa:{sistema}:{id}' ou 'guerra:tarefa_prazo:{sistema}:{id}'). DROP TRIGGER trg_war_hook_task_scores e DROP FUNCTION war_hook_task_scores. Erro de jogo vai para log, sem derrubar o crédito.
- **Regra de negócio:** Tarefa concluída de regra/atribuída = 1 unidade de 'tarefa_concluida'; no prazo (atraso 0 conhecido) = +1 'tarefa_no_prazo'; atraso desconhecido não dá bônus; própria não pontua; uma vez por tarefa.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos de tarefa (via tarefa.concluida)
- **Depende de:** 204 (RT-10-06), bloco RT-03
- **Pronto quando:** No banco descartável, com uma guerra ativa que tem as métricas tarefa_concluida e tarefa_no_prazo, um evento tarefa.concluida de regra no prazo grava 2 linhas em department_war_contributions. O mesmo evento repetido não grava mais nada. Uma tarefa própria grava 0. Uma tarefa sem prazo grava só 1 (tarefa_concluida). pg_trigger não mostra mais trg_war_hook_task_scores, e a função war_hook_task_scores não existe mais.
- **Itens do inventário:** I23, I107, I213, I284, I108, I311

### 206. Ligar o dano no chefão ao crédito aceito com uma chave só  `RT-10-08`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Tarefa de regra/atribuída entregue no prazo e sem retrabalho dá 10 de dano no chefão do departamento, uma única vez. Hoje há dois caminhos com chaves diferentes (o gatilho e o front, que bate até em tarefa atrasada), o que daria dois golpes na mesma tarefa.

- **De (Task Gifts):** supabase/migrations/20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82-104 (boss_hook_task_scores, chave 'boss:task_score:{id}'); src/services/positionsService.ts:330-336 (bate também em 'late', chave 'task_score:{id}'); src/services/bossBattleService.ts:110-135; src/lib/bossBattle.ts:33-37
- **Para:** task_gifts_v2/supabase/migrations/<nova>_jogos_consomem_credito_tarefa.sql (consumidor chama apply_boss_damage_internal) + remoção em src/services/positionsService.ts
- **Como:** O consumidor do crédito aceito chama apply_boss_damage_internal(colaborador, 'task_score', 'boss:tarefa:{sistema}:{id}', tarefa_dono_id). A origem precisa continuar 'task_score', por três motivos: a função só aceita task_score/trail_completion/attendance/quiz (20260728131056:24), o dano vem de damage_rules.base.task_score e a tabela boss_battle_damage só aceita essas origens (CHECK em 20260728125833:32). Com origem 'tarefa', a função devolve NULL sem erro e o chefão não leva dano nenhum. A função não recebe multiplicador e hoje bate sempre 1x. Se o dono aprovar o combo na ficha do RT-10-01, entra um 5º parâmetro limitado a maxMultiplier; sem aprovação, fica 1x. A chave de repetição vale por batalha (battle_id + dedupe_key). DROP TRIGGER trg_boss_damage_task_scores e DROP FUNCTION boss_hook_task_scores. Sai a chamada a registrarDanoNoChefao({source:'task_score'}) em src/services/positionsService.ts:333-336.
- **Regra de negócio:** 10 de dano por tarefa no prazo e sem retrabalho, uma vez por tarefa; atrasada não golpeia; própria não golpeia; combo só se o dono aprovar, e sempre limitado ao teto.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 204 (RT-10-06), 199 (RT-10-01), bloco RT-03
- **Pronto quando:** No banco descartável, uma tarefa no prazo tira 10 de vida do chefão ativo uma única vez (1 linha em boss_battle_damage com source 'task_score' e dedupe_key 'boss:tarefa:{sistema}:{id}'). Repetir o evento, ou reabrir e concluir de novo, não tira mais nada. Tarefa atrasada tira 0, e tarefa própria também. pg_trigger não mostra mais trg_boss_damage_task_scores. A busca por 'registrarDanoNoChefao' em src/services/positionsService.ts não acha nada.
- **Itens do inventário:** I25, I109, I111, I211, I282, I374, I356

### 207. Mostrar no feed e na linha do tempo a tarefa concluída com pontos, sem expor o conteúdo  `RT-10-09`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** a fazer

O colega vê 'concluiu uma tarefa no prazo (+X)' no feed, o que dá reconhecimento sem mostrar do que se trata. A comparação semanal e o painel em tempo real passam a separar tarefa, missão e trilha, que hoje se misturam.

- **De (Task Gifts):** src/services/socialFeedService.ts:9,31,63,119; src/components/profile/ProfileActivityTimeline.tsx:15; src/components/social/FeedFilters.tsx:11-18; src/components/WeeklyPerformanceComparison.tsx:46; src/pages/RealTimeAnalytics.tsx:23,106; src/services/trailsService.ts:309 (trilha grava 'quest_completed')
- **Para:** camada de pontos do Task Gifts (atividade gravada pelo consumidor) e telas de feed
- **Como:** O consumidor grava uma atividade 'tarefa_concluida' só quando o crédito é novo, com tipo e pontos e sem título. Feed e filtros ganham o tipo novo; a trilha passa a gravar a ação própria em vez de 'quest_completed'.
- **Regra de negócio:** Feed nunca mostra título nem cliente da tarefa; tarefa criada para si mesma não aparece; estorno apaga ou corrige a atividade.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 67 (RT-03-11), 73 (RT-03-17)
- **Pronto quando:** Teste: crédito novo gera 1 atividade sem título; evento repetido não gera outra; estorno some com ela; a comparação semanal conta tarefa e missão em colunas separadas.
- **Itens do inventário:** NOVO-10

### 208. Ligar o pacote de 3 cartas ao crédito aceito e apagar o gatilho  `RT-10-10`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quem entrega no prazo e sem retrabalho uma tarefa de regra ou atribuída ganha um pacote de 3 cartas, uma vez por tarefa. Hoje o gatilho está armado sobre uma tabela que ninguém preenche, e dispararia sozinho no dia em que alguém escrevesse nela.

- **De (Task Gifts):** supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:20-57 (chave 'pack:task:{id}', card_pack_hook_task_scores); 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:28-29; src/lib/cardPackTriggers.ts:31
- **Para:** task_gifts_v2/supabase/migrations/<nova>_jogos_consomem_credito_tarefa.sql (consumidor chama _grant_card_pack_internal)
- **Como:** O consumidor chama _grant_card_pack_internal(colaborador, 'task', '{sistema}:{id}', 3). A chave 'pack:task:{sistema}:{id}' e o ON CONFLICT que já existem impedem pacote duplicado. DROP TRIGGER trg_card_pack_task_scores e DROP FUNCTION card_pack_hook_task_scores.
- **Regra de negócio:** 3 cartas por tarefa no prazo (atraso 0 conhecido) e sem retrabalho; própria não rende; uma vez por tarefa.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 204 (RT-10-06), bloco RT-03
- **Pronto quando:** No banco descartável, uma tarefa no prazo grava 1 linha em card_packs com source 'task', dedupe_key 'pack:task:{sistema}:{id}' e size 3. O evento repetido não grava outra. Uma tarefa sem prazo grava 0, e uma tarefa própria também. pg_trigger não mostra mais trg_card_pack_task_scores, e a função card_pack_hook_task_scores não existe mais.
- **Itens do inventário:** I24, I112, I212, I281, I374

### 209. Conceder raspadinha por tarefa no servidor, se o dono quiser  `RT-10-11`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

A tela diz 'conclua tarefas para ganhar raspadinhas', mas nenhum caminho concede isso. Se o dono quiser o prêmio, ele nasce no servidor junto com os outros efeitos. Se não quiser, o texto deixa de prometer.

- **De (Task Gifts):** supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:236-253; scripts/db-tests/forjas-criticas.sql:255-300 (caso 276-277); src/pages/ScratchCardPage.tsx:24,80,104; src/services/scratchCardService.ts:6
- **Para:** task_gifts_v2/supabase/migrations/<nova>_jogos_consomem_credito_tarefa.sql (ramo raspadinha, desligado por padrão) ou remoção da palavra 'tarefas' em src/pages/ScratchCardPage.tsx
- **Como:** Com o 'sim' do RT-10-01: ramo no consumidor que insere a raspadinha com origem 'task' e chave 'scratch:tarefa:{sistema}:{id}', mantendo grant_scratch_card recusando 'task' vindo do navegador (42501). Com o 'não': remover 'tarefas' das linhas 80 e 104 e deixar a origem 'task' só para leitura.
- **Regra de negócio:** Raspadinha por tarefa, se existir, sai do servidor, uma vez por tarefa e só para regra/atribuída.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 199 (RT-10-01), 204 (RT-10-06)
- **Pronto quando:** Resposta do dono aplicada: ou o teste de banco mostra 1 raspadinha por tarefa e o caso 276-277 continua recusando o navegador, ou a tela deixa de citar tarefas.
- **Itens do inventário:** I65, I310, I219

### 210. Fazer as casas de tarefa do bingo contarem pelo extrato de créditos  `RT-10-12`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

As 6 das 24 casas da cartela que dependem de tarefa passam a marcar. Hoje elas comparam o status com 'completed', que não existe: nunca marcam e podem travar a sincronia da cartela inteira.

- **De (Task Gifts):** supabase/migrations/20260806232000_bingo_rpcs_only.sql:9-30 (ramos tasks_completed/tasks_on_time/tasks_no_rework com status = 'completed'); versão original 20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:106-127
- **Para:** task_gifts_v2/supabase/migrations/<nova>_bingo_conta_extrato_tarefa.sql (CREATE OR REPLACE bingo_metric_value)
- **Como:** Reescrever só os três ramos de tarefa para contar, no extrato do RT-04 (C-12), os créditos aceitos do colaborador no período da cartela: concluídas = origem regra/atribuída; no prazo = atraso 0 conhecido; sem retrabalho = sem reabertura antes da conclusão. Os outros ramos (presença etc.) ficam como estão.
- **Regra de negócio:** Casa de tarefa conta só crédito aceito; tarefa própria fora; reabertura tira a tarefa da contagem de 'sem retrabalho'; o bingo continua sem estornar linha já paga.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04, 200 (RT-10-02)
- **Pronto quando:** No banco descartável, 5 créditos aceitos no mês fazem a casa 'Concluir 5 tarefas' marcar. 2 tarefas próprias não mudam nada. A cartela sincroniza sem erro. grep 'completed' na nova versão de bingo_metric_value não acha nada.
- **Itens do inventário:** I26, I115, I218, I285

### 211. Criar o teste da contagem de tarefas do bingo  `RT-10-13`

**Tipo:** portar_teste · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

A bateria do bingo que existe testa pagamento de linha e cartela, mas nunca a contagem de tarefas, e por isso deixou passar o 'completed'. Entra um teste dedicado à contagem, para o defeito não voltar.

- **De (Task Gifts):** src/test/bingoRpc.simulation.test.ts:218-447 (simula créditos e linhas, mas não a contagem; 'insufficient_tasks' na :251 são casas, não tarefas)
- **Para:** task_gifts_v2/scripts/db-tests/jogos-tarefa.sql (bloco bingo) + task_gifts_v2/src/test/bingoTarefa.simulation.test.ts (novo)
- **Como:** Cenários com extrato simulado (própria, sem prazo, atrasada, reaberta, fora do período) contra bingo_metric_value no banco descartável e contra uma função pura equivalente. A bateria antiga continua como está.
- **Regra de negócio:** A contagem do bingo segue a definição do RT-10-02.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 210 (RT-10-12), bloco RT-12
- **Pronto quando:** Pelo menos 200 cenários de contagem passam no banco e no TS com o mesmo número. Trocar o filtro para 'completed' faz o teste falhar.
- **Itens do inventário:** I365, I371

### 212. Recalibrar as metas das 6 casas de tarefa do bingo com o ritmo real  `RT-10-14`

**Tipo:** migrar_dado · **Reaproveitamento:** só a ideia · **Estado:** a fazer

As metas de 1, 5 e 15 tarefas foram chutadas antes de existir qualquer tarefa. Com a média real de cada time (RT-10-17), o dono recebe uma proposta de meta que dá para cumprir no mês, e a cartela deixa de ter casas impossíveis.

- **De (Task Gifts):** supabase/migrations/20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:434-440 (casas semeadas: 1/5/15 concluídas, 3/10 no prazo, 5 sem retrabalho)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_bingo_metas_tarefa.sql (UPDATE de target_value em bingo_board_tasks da rodada vigente) + proposta ao dono
- **Como:** Ler o ritmo real por pessoa (RT-10-17) e propor metas proporcionais à média mensal, por exemplo 25%, 75% e 150% para concluídas, aplicando a taxa de no prazo às casas de prazo. Aplicar na rodada vigente só depois da aprovação. Hoje há 1 cartela e 24 casas em produção, e nada a migrar além das metas. Sem histórico (RT-10-17 devolve 'sem histórico'), as metas atuais ficam.
- **Regra de negócio:** Meta de casa de tarefa calibrada pelo ritmo real e aprovada pelo dono. Sem histórico, nada muda.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 210 (RT-10-12), 215 (RT-10-17)
- **Pronto quando:** Tabela com meta atual e meta proposta para as 6 casas, ao lado da média do time e do tamanho da amostra, aprovada pelo dono com data. A migration aplicada muda só target_value das casas tasks_completed, tasks_on_time e tasks_no_rework da rodada vigente: as outras 18 casas ficam iguais, conferido por SELECT antes/depois.
- **Itens do inventário:** I312, I371

### 213. Tirar a contagem de tarefas do cache do ranking  `RT-10-15`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O ranking em cache conta tarefas numa tabela que ninguém preenche, a cada 5 minutos, e nenhuma tela lê essa coluna. Ela sai, para não parecer que existe um ranking de tarefas confiável.

- **De (Task Gifts):** supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:29-78 (view; tasks_completed em :47 e :57-60); cron refresh-leaderboard-cache :155-162; leitura só da idade em 20261228130000_recupera_funcoes_e_views_ausentes.sql:177
- **Para:** task_gifts_v2/supabase/migrations/<nova>_leaderboard_cache_sem_tarefa.sql (recria a view sem o join em task_scores)
- **Como:** Recriar a materialized view sem a subconsulta de task_scores e sem a coluna tasks_completed, mantendo cached_at, que o painel de saúde lê (20261228130000:177). Na mesma migration, recriar o índice único idx_leaderboard_cache_user (20261228120000:64): sem ele, o REFRESH MATERIALIZED VIEW CONCURRENTLY do cron refresh-leaderboard-cache falha. Refazer também os GRANT/REVOKE da view (20261228150000). Se o dono não usa o cache para mais nada, apagar o cache inteiro fica fora deste bloco.
- **Regra de negócio:** Contagem de tarefa por pessoa só sai do extrato de pontos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 214 (RT-10-16)
- **Pronto quando:** leaderboard_cache sem a coluna tasks_completed e sem referência a task_scores. O painel de saúde continua mostrando a idade do cache. O cron segue verde.
- **Itens do inventário:** I27, I116, I286

### 214. Montar o ranking por tarefa lendo o extrato  `RT-10-16`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Se o ranking mostrar tarefas, os números saem do mesmo extrato que a pessoa vê e pode contestar: concluídas, no prazo e atrasadas no período, por pessoa e por departamento, separadas por origem. Assim o ranking não diverge do extrato.

- **De (Task Gifts):** supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:44-60 (ideia de juntar contagem de tarefa ao ranking, por departamento)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_ranking_tarefas.sql (RPC ranking_tarefas(periodo, departamento)) sobre o extrato da etapa 175 (C-12)
- **Como:** RPC SECURITY DEFINER que agrega as linhas do extrato (RT-04/C-12) do período, com colunas concluidas_regra, concluidas_atribuida, no_prazo e atrasadas, e própria só como informação, sem entrar na ordem. RLS: cada um vê o próprio departamento, e o gestor vê os que lidera.
- **Regra de negócio:** A ordem do ranking por tarefa ignora tarefa própria. Os números batem com o extrato linha a linha.
- **Sistemas beneficiados:** Task Gifts V2, Zapp (Minhas tarefas, se exibir)
- **Depende de:** bloco RT-04
- **Pronto quando:** No banco descartável, o total da RPC para uma pessoa é igual à soma das linhas do extrato dela. A própria não altera a posição. Usuário comum não vê outro departamento.
- **Itens do inventário:** I286, I27

### 215. Calcular o ritmo real de tarefas por pessoa e departamento  `RT-10-17`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Uma conta única da média real de tarefas concluídas (regra/atribuída) por pessoa por dia útil, nos últimos 30 dias, por departamento. Serve ao planejador do chefão, às metas do bingo e aos indicadores, no lugar de números inventados.

- **De (Task Gifts):** src/lib/bossBattlePlanner.ts:29-46 (DEFAULT_PACE com 1,2 tarefa/pessoa/dia fixo)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_ritmo_tarefas.sql (RPC ritmo_tarefas_departamento(departamento, dias))
- **Como:** Agregar os créditos aceitos do extrato por departamento e dividir pelo número de pessoas ativas e pelos dias úteis de segunda a sexta. Feriados só são descontados se o Task Gifts tiver o espelho tarefa_feriados, alimentado por calendario.feriado.criado/removido do DP V3 (contratos/registro.json:26-43). Sem espelho, conta segunda a sexta e marca 'sem feriados'. A RPC devolve também a taxa de 'no prazo' e o tamanho da amostra.
- **Regra de negócio:** Ritmo conta só crédito aceito de regra/atribuída. Amostra com menos de 10 dias úteis devolve 'sem histórico'.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04
- **Pronto quando:** Com extrato simulado de 3 pessoas e 20 dias úteis, a RPC devolve a média esperada (conferida à mão). Com 5 dias, devolve 'sem histórico'.
- **Itens do inventário:** I110, I215

### 216. Trocar o chute de 1,2 tarefa/pessoa/dia do planejador do chefão pela média real  `RT-10-18`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Ao montar uma batalha, o admin passa a ver a vida do chefão calculada com o ritmo real do time, e não com 1,2 tarefa por pessoa por dia, que nunca aconteceu. Assim a batalha fica possível de vencer.

- **De (Task Gifts):** src/lib/bossBattlePlanner.ts:29-46 (DEFAULT_PACE) e :105-116 (dano diário); src/lib/bossBattle.ts:33-37; usado em src/components/boss/BossBattleAdminDialog.tsx:30-33
- **Para:** task_gifts_v2/src/lib/bossBattlePlanner.ts + src/components/boss/BossBattleAdminDialog.tsx + src/test/bossBattlePlanner.simulation.test.ts
- **Como:** O diálogo busca ritmo_tarefas_departamento e passa tasksPerPersonPerDay. Sem histórico, mantém 1,2 como reserva e mostra o aviso 'ritmo estimado, sem histórico'. A conta pura do planejador não muda, só a origem do número.
- **Regra de negócio:** A projeção do chefão usa o ritmo real quando existe. O valor fixo só serve de reserva, sempre com aviso na tela.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 215 (RT-10-17), 206 (RT-10-08)
- **Pronto quando:** Com ritmo 0,6 vindo da RPC, a parte de dano por tarefa na projeção (base.task_score x tarefas por pessoa por dia, em bossBattlePlanner.ts:112-113) cai pela metade em relação a 1,2. Presença, quiz e trilha não mudam. Sem histórico, a tela mostra o aviso 'ritmo estimado, sem histórico'. bossBattlePlanner.simulation.test.ts continua verde.
- **Itens do inventário:** I110, I215

### 217. Fazer o índice de alto potencial ler a entrega no prazo do extrato  `RT-10-19`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

O painel de alto potencial do gestor passa a usar a entrega no prazo de verdade. Hoje a taxa dá sempre 0, porque lê uma tabela vazia, e isso rebaixa todo mundo no pilar de desempenho.

- **De (Task Gifts):** src/services/highPotentialService.ts:30-33 (taskOnTimeRate), :176-182 (lê task_scores), :227-240, :276-283 (peso 0,3 no pilar desempenho); src/components/manager/HighPotentialsPanel.tsx:29; src/test/highPotentialService.test.ts:161-172
- **Para:** task_gifts_v2/src/services/highPotentialService.ts + RPC taxa_no_prazo_tarefas(colaborador, dias) sobre o extrato + src/test/highPotentialService.test.ts
- **Como:** Trocar a leitura de task_scores por uma RPC que conta, no extrato, as tarefas de regra/atribuída com atraso conhecido: no prazo dividido pelo total. Sem nenhuma tarefa medida, a taxa fica neutra (50, como já é feito com metas na :278), e não 0. O peso 0,3 só muda com a palavra do dono.
- **Regra de negócio:** A taxa no prazo exclui tarefa própria e tarefa sem prazo. Sem dado, o valor é neutro e não pune.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04, 200 (RT-10-02)
- **Pronto quando:** Teste: 3 de 4 tarefas medidas no prazo dá 75. Só tarefas próprias dá neutro (50). grep 'task_scores' em highPotentialService.ts não acha nada.
- **Itens do inventário:** I43, I160, I216, I287

### 218. Não lançar débito de atraso em dia de férias, afastamento ou depois do desligamento  `RT-10-20`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Ninguém perde pontos por tarefa vencida enquanto está de férias ou afastado, nem depois de sair da empresa. Sem isso, a primeira férias depois do lançamento vira reclamação e contestação em massa.

- **De (Task Gifts):** nenhuma (o Task Gifts não tem dado de ausência; supabase/migrations/20251213022800_5c4135c0-8a6d-4241-8fc3-b7b0d389fb3f.sql:17,77 tem só o horário de expediente por departamento, que NÃO deve ser a fonte)
- **Para:** camada de pontos do Task Gifts (lançamento diário da RT-04-09) lendo eventos de ausência e desligamento do DP V3
- **Como:** Antes de lançar o débito do dia, o job confere no espelho de ausências (alimentado pelo DP V3) se o responsável estava fora naquele dia útil. Se estava, pula sem gravar e anota o motivo no registro de estado da tarefa.
- **Regra de negócio:** Dia de ausência registrada no DP não conta como dia de atraso para pontos; desligado não recebe débito.
- **Sistemas beneficiados:** Task Gifts V2, DP V3
- **Depende de:** 93 (RT-04-09), 43 (RT-02-07)
- **Pronto quando:** Teste de banco: tarefa vencida com responsável de férias em 2 dos 5 dias úteis gera 3 débitos; desligado no dia 3 gera só 2; attendance_settings não é lido pelo lançamento.
- **Itens do inventário:** NOVO-11

### 219. Conferir o painel de alto potencial e a sucessão com dados simulados  `RT-10-21`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

A sucessão herda o índice de alto potencial. Antes de ligar, confere-se com um time simulado que a troca de fonte não vira a ordem de ponta-cabeça: quem entrega no prazo sobe, quem só faz tarefa própria não ganha nada e quem não tem dado não é punido.

- **De (Task Gifts):** src/services/successionService.ts:2,80,171 (usa identifyHighPotentials); src/components/manager/HighPotentialsPanel.tsx
- **Para:** task_gifts_v2/src/test/highPotentialSucessao.simulation.test.ts (novo)
- **Como:** Time de 20 perfis simulados com extrato variado. Compara a ordem antes e depois (RT-10-19 e RT-10-20) e registra a diferença para o dono ver.
- **Regra de negócio:** Tarefa própria não melhora nem piora a posição no alto potencial nem na sucessão.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 217 (RT-10-19), 74 (RT-03-18)
- **Pronto quando:** Teste verde com as 3 propriedades (no prazo sobe, própria neutra, sem dado neutro). O relatório antes/depois é entregue ao dono.
- **Itens do inventário:** I216, I287

### 220. Fazer a competência 'Resolução de Problemas' contar tarefas no prazo  `RT-10-22`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Pela DD-88 as quests de tarefa saem do Task Gifts e a nota de 'Resolução de Problemas' travaria. Ela passa a somar também as tarefas de regra/atribuída entregues no prazo, recebidas dos sistemas, e o aviso de lacuna deixa de sugerir só 'quests de maior dificuldade'.

- **De (Task Gifts):** supabase/functions/competency-alerts/index.ts:28-32,64-69,103-110 (15 pontos por quest até 100),160-163,253-313; src/services/competencyService.ts:28-40,85-110; src/hooks/useCompetencyAlerts.ts
- **Para:** task_gifts_v2/supabase/functions/competency-alerts/index.ts + src/services/competencyService.ts (leem a RPC do extrato)
- **Como:** Somar ao que já existe uma parcela vinda do extrato (tarefas no prazo nos últimos 90 dias), com o mesmo teto 100. Os pontos por tarefa ficam na ficha do dono, com proposta de 5 por tarefa. As missões que continuam no Task Gifts seguem contando (I161). O texto do development_tip passa a citar tarefas no prazo.
- **Regra de negócio:** Competência por tarefa conta só tarefa de regra/atribuída entregue no prazo. Missão e tarefa não contam em dobro (RT-11).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04, bloco RT-11, 199 (RT-10-01)
- **Pronto quando:** Um colaborador sem quest e com 10 tarefas no prazo deixa de receber 'competency_gap'. A mesma tarefa usada em passo de missão (RT-11) conta uma vez só. Um teste novo da conta de 'Resolução de Problemas' cobre os casos própria, atrasada, sem prazo e teto 100. supabase/functions/_shared/contracts/validation.contract.spec.ts continua verde.
- **Itens do inventário:** I52, I161

### 221. Trocar o sinal de desengajamento do churn pelo histórico de tarefas  `RT-10-23`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A previsão de risco de saída usa hoje um contador de quests, que vai parar com a DD-88. Ela passa a receber concluídas, atrasadas, dias úteis médios de atraso e a tendência dos últimos 30 dias contra os 30 anteriores. Atraso que se repete é sinal de risco mais forte do que um contador solto.

- **De (Task Gifts):** supabase/functions/churn-prediction/index.ts:12-29 (UserMetrics.questsCompleted),70-73,146-163,168-180; src/services/churnPredictionService.ts; src/hooks/useChurnPrediction.ts
- **Para:** task_gifts_v2/supabase/functions/churn-prediction/index.ts (métricas novas vindas da RPC do extrato)
- **Como:** Acrescentar tarefasConcluidas30d, tarefasAtrasadas30d, atrasoMedioDiasUteis e variacaoTarefas ao UserMetrics, lidos do extrato (só regra/atribuída), e mudar o texto enviado à IA. questsCompleted fica só enquanto houver missão.
- **Regra de negócio:** Tarefa própria não entra no sinal de risco. Os dados de tarefa só vão para admin/gestor, como hoje.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04
- **Pronto quando:** O payload enviado à IA tem os 4 campos novos para um colaborador simulado. Sem tarefa, eles vão como 0, e não ausentes. O perfil não admin continua recebendo 403.
- **Itens do inventário:** I54

### 222. Mandar à recomendação de trilhas o histórico de tarefas em vez das quests  `RT-10-24`

**Tipo:** portar_codigo · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A IA que sugere trilhas lê hoje as quests concluídas e as etiquetas delas. Depois da DD-88, o que diz no que a pessoa trabalha é o histórico de tarefas: tipos mais frequentes, sistemas e onde ela atrasa. A sugestão fica mais ligada ao trabalho real.

- **De (Task Gifts):** supabase/functions/trail-recommendations/index.ts:44-48,128-132,152,180,188,198,229; chamada por src/components/TrailRecommendations.tsx:57 e src/components/manager/TeamCompetencyDashboard.tsx:82
- **Para:** task_gifts_v2/supabase/functions/trail-recommendations/index.ts
- **Como:** Trocar a leitura de quest_assignments/custom_quests por um resumo do extrato: os 5 tipos mais concluídos, a taxa no prazo por tipo e os tipos com mais atraso, só de regra/atribuída. O título da tarefa não vai para a IA, só o tipo e o sistema.
- **Regra de negócio:** Para a IA vai só o resumo por tipo, sem título nem dado do cliente.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-04
- **Pronto quando:** O texto enviado à IA de um colaborador simulado traz os tipos e as taxas e nenhum título de tarefa. As duas telas chamadoras continuam abrindo.
- **Itens do inventário:** I53

### 223. Corrigir o que o coach de IA ensina sobre pontos de tarefa  `RT-10-25`

**Tipo:** portar_ui · **Reaproveitamento:** só a ideia · **Estado:** a fazer

O coach diz que se ganha XP 'completando quests' e que há 'missões diárias, semanais e mensais'. Depois da DD-88 isso deixa de ser verdade. Ele passa a explicar que o ponto vem das tarefas feitas no sistema de cada time, que tarefa criada para si mesma não pontua e que a entrega no prazo rende bônus e prêmios de jogo.

- **De (Task Gifts):** supabase/functions/ai-coach/index.ts:14-31 (quests na :24, missões na :28),126; supabase/functions/_shared/contracts/ai-coach.ts:35 (questsCompleted); src/hooks/useAICoach.ts:167
- **Para:** task_gifts_v2/supabase/functions/ai-coach/index.ts + _shared/contracts/ai-coach.ts + src/hooks/useAICoach.ts
- **Como:** Reescrever as linhas do texto fixo; acrescentar ao contrato tarefasConcluidas e taxaNoPrazo (opcionais); o hook manda esses números a partir do extrato; questsCompleted segue enquanto houver missão.
- **Regra de negócio:** O coach repete as regras aprovadas: própria não pontua, prazo só muda por quem criou ou pelo chefe, ponto vem do sistema do time.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 200 (RT-10-02), bloco RT-04
- **Pronto quando:** O texto fixo não cita 'completando quests' como fonte principal e cita 'tarefa criada para si mesma não pontua'. O contrato aceita os 2 campos novos. O teste do contrato passa.
- **Itens do inventário:** I55

### 224. Revisar os textos de tela que prometem prêmio por tarefa  `RT-10-26`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

As telas de chefão, cartas, guerra, bingo e raspadinha prometem prêmio por tarefa que hoje nunca chega, e isso gera desconfiança. Os textos passam a dizer a regra exata: só tarefa de regra ou pedida por outra pessoa, entregue no prazo, conta uma vez. Até a fonte ligar, a menção a tarefa fica escondida, se o dono assim decidir.

- **De (Task Gifts):** src/components/boss/BossDamageSourcesCard.tsx:10-16; src/pages/BossBattlePage.tsx:57,254; src/components/cards/PackList.tsx:10,46; src/lib/cardPackNotifications.ts:36-37; src/components/GameNotificationPreferences.tsx:32; src/components/war/WarLiveFeed.tsx:71; src/pages/DepartmentWarPage.tsx:432; src/components/war/DepartmentWarConfigDialog.tsx:59-60; src/pages/BingoPage.tsx:140; src/pages/ScratchCardPage.tsx:24,80,104; src/services/tradingCardsService.ts:6; src/services/scratchCardService.ts:6
- **Para:** task_gifts_v2/src (os mesmos arquivos)
- **Como:** Ajustar cada frase à definição do RT-10-02, por exemplo 'Tarefa entregue no prazo (não vale tarefa criada para você mesmo)'. Rótulo do preset da guerra: 'Tarefa concluída (de regra ou pedida)'. Uma chave liga/desliga por jogo mostra o texto antigo ou esconde a menção conforme a ficha do RT-10-01. Textos revisados com o skill de UX.
- **Regra de negócio:** Nenhuma tela promete prêmio por tarefa enquanto a fonte daquele jogo não estiver ligada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 199 (RT-10-01), 205 (RT-10-07), 206 (RT-10-08), 208 (RT-10-10), 209 (RT-10-11), 210 (RT-10-12)
- **Pronto quando:** Todas as linhas listadas foram revisadas. Com a chave de um jogo desligada, a tela daquele jogo não cita tarefa. Os testes de tela existentes passam com os textos novos.
- **Itens do inventário:** I113, I114, I214, I219, I313, I108, I311

### 225. Ensaiar de ponta a ponta, do evento de tarefa aos jogos e indicadores, em banco descartável  `RT-10-27`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de ligar em produção, um ensaio mostra o caminho inteiro: um evento tarefa.concluida assinado entra, vira crédito e move guerra, chefão, cartas, bingo, ranking e alto potencial. Repetir não duplica, tarefa própria não move nada e a reabertura segue a decisão do dono.

- **De (Task Gifts):** nenhuma (ensaio novo; usa scripts/db-tests como formato)
- **Para:** task_gifts_v2/scripts/db-tests/jogos-tarefa-ponta-a-ponta.sql (novo)
- **Como:** Sobe o esquema mínimo, a caixa de entrada (RT-02), as regras de pontos (RT-03) e as migrations deste bloco. Injeta 8 eventos roteirizados (regra no prazo, atribuída atrasada, própria, sem prazo, repetido, reaberta e reconcluída, fora de ordem, de outro sistema) e confere cada tabela de jogo. Também confere que não resta gatilho em task_scores.
- **Regra de negócio:** Todas as regras do RT-10-02 valem ao mesmo tempo, num mesmo fluxo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 205 (RT-10-07), 206 (RT-10-08), 52 (RT-02-16), 208 (RT-10-10), 210 (RT-10-12), 214 (RT-10-16), 217 (RT-10-19), bloco RT-12
- **Pronto quando:** O script termina com 0 falhas nos 8 roteiros. A consulta a pg_trigger mostra 0 gatilhos em public.task_scores. O resultado é anexado ao PR.
- **Itens do inventário:** I23, I24, I25, I26, I374

### 226. Ligar os jogos por tarefa em produção, um a um, e acompanhar duas semanas  `RT-10-28`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Os jogos entram no ar em ordem (cartas, chefão, guerra, bingo, depois raspadinha, se aprovada), cada um com a sua chave. Em duas semanas o dono vê, por relatório, quantos prêmios saíram, que nenhum saiu duplicado nem para tarefa própria, e só então os textos voltam a prometer o prêmio.

- **De (Task Gifts):** nenhuma
- **Para:** Task Gifts V2 produção (chaves liga/desliga por jogo) + doc do ecossistema (registro de entrada no ar)
- **Como:** Depois que o Task Gifts estiver recebendo eventos (RT-13), ligar um jogo por vez, com a consulta diária 'prêmios por tarefa x créditos aceitos x duplicatas' e um alarme quando houver duplicata ou prêmio para própria. Se aparecer anomalia, a chave do jogo volta para desligado.
- **Regra de negócio:** Jogo com prêmio duplicado ou dado a tarefa própria é desligado na hora, até ser corrigido.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos de tarefa (via tarefa.concluida)
- **Depende de:** 225 (RT-10-27), 224 (RT-10-26), bloco RT-13
- **Pronto quando:** Relatório de 14 dias com 0 duplicatas e 0 prêmios para tarefa própria em cada jogo ligado, assinado pelo dono. Os textos de tela foram religados.
- **Itens do inventário:** I313, I219


---

## Bloco RT-11 — Missões ligadas a conjuntos de tarefas no Task Gifts (complementa etapa 172 C-09)

_Efeito no negócio: a missão deixa de ser autodeclarada e passa a andar sozinha quando as tarefas reais são concluídas. Missões (custom_quests, quest_steps, quest_assignments) continuam como jogo no Task Gifts, mas cada passo passa a ser cumprido por tarefas concluídas ('até a data Z'); missão de departamento ganha a métrica 'tarefa_concluida' alimentada pelo crédito aceito, no servidor; resgate só concluída, uma vez e pelo dono; conquistas por tarefas atribuídas/de regra concluídas. Corrigir ou descartar com motivo as falhas: concluir missão sem conferir etapas, pessoa alterando qualquer coluna da própria atribuição, XP por etapa exibido e nunca pago, edição que apaga e regrava etapas sem transação, atribuição repetida, avanço de missão de departamento com incremento livre pelo navegador. Telas, hooks, serviços, widgets diários e de departamento, busca e auditoria de quest ficam no Task Gifts sem levar ao promo-tarefas; desafios semanais e missões de mentoria não entram._

### 227. Decidir com o dono as regras da missão que se cumpre por tarefas  `RT-11-01`

**Tipo:** decidir · **Reaproveitamento:** só a ideia · **Estado:** decisão pendente do dono

Fecha as escolhas que mudam o resultado antes de construir: a missão continua como jogo no Task Gifts e cada passo vale 'N tarefas concluídas do tipo X (ou do sistema Y) até a data Z'. Decide quatro pontos em aberto: XP por etapa (pagar de verdade ou tirar da tela; recomendado tirar), prazo em dias e limite de participantes (aplicar no banco ou remover; recomendado aplicar), se a recompensa da missão soma ao ponto da tarefa (recomendado somar, sem substituir) e se a missão de departamento conta por pessoa ou pelo time inteiro (recomendado: cada pessoa do departamento avança com as tarefas aceitas do time e resgata uma vez).

- **De (Task Gifts):** supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:8-46 (custom_quests, quest_steps.xp_reward:34, deadline_days/max_participants:19-20); src/components/quest-builder/QuestStepEditor.tsx:8-28; supabase/migrations/20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:5-20
- **Para:** doc do ecossistema (Task_Gifts_V2.md, seção Missões) + registro de decisão do RT-00
- **Como:** Levar as quatro perguntas com a recomendação ao dono na mesma rodada das decisões do RT-00 e gravar as respostas no doc do ecossistema. Nenhuma etapa de esquema deste bloco começa sem esse registro.
- **Regra de negócio:** Missão é jogo e não atribui trabalho (DD-88). Tarefa criada para si mesma não conta para missão, assim como não gera ponto.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00, 172 (C-09)
- **Pronto quando:** Doc do ecossistema traz as 4 respostas do dono com data. Cada resposta aponta a etapa deste bloco que a aplica: XP por etapa no RT-11-06, prazo e limite de participantes no RT-11-04, recompensa da missão somada ao ponto da tarefa no RT-11-10, e missão de departamento por pessoa ou pelo time no RT-11-12.
- **Itens do inventário:** I29, I289, I294, I295, I33

### 228. Contar em produção as linhas de missão e o contador antes de mexer  `RT-11-02`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Confirma que não há missão, atribuição, progresso de departamento nem contador de missões com valor a preservar. O relatório do banco indica 0 linhas, mas foi conferido sem acesso ao vivo. Se aparecer dado, nenhuma etapa de descarte apaga sem um plano de preservação.

- **De (Task Gifts):** supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:8-46; supabase/migrations/20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:5-25; supabase/migrations/20251212191618_c4be8585-0081-43e5-b20c-b46286802027.sql:12 (profiles.quests_completed)
- **Para:** relatório anexo ao PR do RT-11-03 (Task Gifts)
- **Como:** Rodar SELECT count(*) em custom_quests, quest_steps, quest_assignments, department_missions e user_mission_progress, e count(*) WHERE quests_completed > 0 em profiles, no banco de produção do Task Gifts. Anexar o resultado ao PR.
- **Regra de negócio:** Nada é apagado sem contar antes.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 227 (RT-11-01)
- **Pronto quando:** Relatório com as 6 contagens datadas. Se alguma for maior que zero, existe um plano escrito de como preservar ou converter aquelas linhas.
- **Itens do inventário:** I289, I29, I31, I33, I28

### 229. Fechar a edição livre da própria atribuição de missão  `RT-11-03`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje a pessoa pode alterar qualquer coluna da própria linha de missão: trocar por uma missão mais valiosa, pular etapas e marcar como concluída (U14 do relatório do banco). Com a correção, o colaborador só lê a própria atribuição e nada no navegador grava etapa ou conclusão.

- **De (Task Gifts):** supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1211 (política 'Users can update their own progress'); src/services/questsService.ts:204-215 (updateProgress); src/pages/MinhasMissoes.tsx:94-120
- **Para:** task_gifts_v2/supabase/migrations/<nova>_quest_assignments_sem_update_do_cliente.sql
- **Como:** Remover a política 'Users can update their own progress' (que vale para public, não só para authenticated) e revogar UPDATE de authenticated em quest_assignments, deixando a escrita só para as funções do servidor deste bloco. No mesmo PR, esconder o botão 'Concluir esta etapa' de Minhas Missões (MinhasMissoes.tsx:104-117) até o RT-11-20: sem UPDATE ele passa a dar erro, e sem avançar etapa ninguém chega ao botão 'Concluir missão'. A ideia de 'só colunas de trabalho' vem do promo-tarefas (sql/promo_tarefas_modelo.sql:1163-1166).
- **Regra de negócio:** O colaborador não grava o próprio progresso de missão: o avanço vem só da conclusão de tarefas reais.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 228 (RT-11-02)
- **Pronto quando:** Logado como colaborador, um UPDATE em quest_assignments (current_step, quest_id ou completed_at) é recusado. O teste de banco do RT-11-14 cobre o caso.
- **Itens do inventário:** I293, I31, I191

### 230. Impedir atribuição repetida e acima do limite no banco  `RT-11-04`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o banco aceita a mesma pessoa duas vezes na mesma missão, o que daria dois prêmios. Também passa do limite de participantes e ignora o prazo em dias. Depois da correção, a atribuição é única por pessoa e missão, e o limite e o prazo valem de verdade, conforme a decisão do RT-11-01.

- **De (Task Gifts):** src/components/manager/AtribuirQuestDialog.tsx:36-37 (trava só na tela); supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:19-20,39-46 (sem UNIQUE); src/lib/validations.ts:140-150
- **Para:** task_gifts_v2/supabase/migrations/<nova>_quest_atribuicao_unica.sql + src/hooks/useQuests.ts (useAssignQuest)
- **Como:** Criar UNIQUE(quest_id, user_id) e uma função assign_quest no servidor que recusa duplicata, missão não ativa e excesso de participantes, grava o prazo final (started_at + deadline_days) e registra 'quest_assigned' na auditoria. useAssignQuest passa a chamar essa função.
- **Regra de negócio:** Uma pessoa recebe a mesma missão uma vez só. A missão respeita o limite de participantes e o prazo, se o dono mantiver esses campos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 227 (RT-11-01), 229 (RT-11-03)
- **Pronto quando:** Atribuir a mesma pessoa duas vezes devolve erro claro. Com max_participants=2, a terceira atribuição é recusada. A auditoria mostra 'quest_assigned'.
- **Itens do inventário:** I298, I31, I295

### 231. Salvar as etapas da missão de uma vez, sem apagar e regravar  `RT-11-05`

**Tipo:** portar_codigo · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Hoje editar uma missão apaga todas as etapas e cria de novo em chamadas separadas. Se a segunda chamada falhar, a missão fica sem etapas e ninguém consegue concluí-la, e quem está no meio perde a referência da etapa. Depois da correção, a edição é tudo ou nada e uma missão sem etapa não pode ser publicada.

- **De (Task Gifts):** src/hooks/useQuests.ts:135-171 (deleteSteps + createSteps em :149-160); src/pages/MinhasMissoes.tsx:94 (sem etapa a missão não conclui)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_salvar_etapas_da_missao.sql + src/hooks/useQuests.ts (useUpdateQuest)
- **Como:** Criar uma função save_quest_steps(quest_id, etapas jsonb) que, numa transação só, atualiza por id, insere as novas e só remove etapa ainda não cumprida por ninguém, e que registra 'quest_updated'. A ativação da missão recusa missão sem etapas. useUpdateQuest passa a chamar só essa função.
- **Regra de negócio:** Editar a missão nunca embaralha o progresso de quem já começou, e missão sem etapa não vai ao ar.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 229 (RT-11-03)
- **Pronto quando:** Uma falha simulada no meio do salvamento deixa as etapas antigas intactas. Remover uma etapa já cumprida por alguém é recusado. Ativar uma missão sem etapas é recusado.
- **Itens do inventário:** I296, I127, I203

### 232. Tirar da tela o XP por etapa que nunca é pago  `RT-11-06`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Hoje o gestor define XP por etapa (padrão 25) e a tela soma esse total, mas o sistema só paga o XP da missão inteira. A promessa falsa sai da tela. Se o dono decidir pagar por etapa (RT-11-01), esta etapa vira a implementação do crédito com a chave quest_step + id, sem pagar duas vezes.

- **De (Task Gifts):** src/components/quest-builder/QuestStepEditor.tsx:8-13,21-28,116-130; supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:34 (quest_steps.xp_reward); supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:78-84 (crédito usa só custom_quests.xp_reward); src/components/quest-builder/QuestFormSections.tsx:194-211 (total de XP das etapas)
- **Para:** task_gifts_v2/src/components/quest-builder/QuestStepEditor.tsx e QuestFormSections.tsx
- **Como:** Remover o campo xpReward do editor de etapas e o total de XP de etapas do formulário e da prévia, e deixar quest_steps.xp_reward sem uso até a coluna ser removida no RT-13.
- **Regra de negócio:** Item de passo não dá ponto separado sem decisão do dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 227 (RT-11-01)
- **Pronto quando:** O Quest Builder não mostra XP por etapa e o XP exibido é igual ao que economy_reward_source('quest') credita.
- **Itens do inventário:** I294, I133, I195

### 233. Criar no banco o critério 'passo cumprido por N tarefas até a data Z'  `RT-11-07`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o passo da missão não tem critério: só um título e um clique. O passo passa a ter quantidade de tarefas, tipo da tarefa (campo 'tipo' do evento, ex.: cotar_item), sistema dono opcional e data limite. Cada tarefa que contou fica registrada, o que permite recuar com precisão.

- **De (Task Gifts):** supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:29-46 (quest_steps, quest_assignments.current_step); src/services/questsService.ts:10-29 (tipos Quest/QuestStep/QuestAssignment)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_por_tarefas.sql (camada de pontos) + src/services/questsService.ts (tipos)
- **Como:** Adicionar em quest_steps as colunas qtd_tarefas, tarefa_tipo, sistema_dono e ate_data (ou prazo relativo ao started_at). Criar quest_step_tarefas(assignment_id, step_id, sistema_dono, tarefa_dono_id, contada_em) com UNIQUE(assignment_id, sistema_dono, tarefa_dono_id), para que uma tarefa conte para um passo só, e atualizar os tipos TypeScript.
- **Regra de negócio:** Uma tarefa concluída conta uma vez, para um passo só, e só se foi concluída até a data limite do passo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-02, 231 (RT-11-05), 227 (RT-11-01)
- **Pronto quando:** A migração aplica num Postgres descartável. Um passo com qtd_tarefas=10 e tarefa_tipo='cotar_item' é salvo. Inserir a mesma tarefa duas vezes na mesma atribuição é recusado pela UNIQUE.
- **Itens do inventário:** I29, I118, I289, I122

### 234. Avançar o passo sozinho quando o crédito da tarefa é aceito  `RT-11-08`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

A missão deixa de ser autodeclarada: quando o Task Gifts aceita o crédito de uma tarefa concluída (C-02 e limites C-07), ela conta para o passo certo das missões ativas da pessoa e o passo avança sozinho. Tarefa própria, tarefa sem responsável, crédito recusado pelo limite ou tarefa concluída depois da data limite não contam.

- **De (Task Gifts):** src/services/questsService.ts:204-215 (updateProgress manual); src/pages/MinhasMissoes.tsx:94-120; supabase/migrations/20261230000000_economia_valor_no_servidor.sql:372-408 (padrão 'marca o fato e credita com chave')
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_por_tarefas.sql (função quest_registrar_tarefa chamada pelo consumidor do RT-03)
- **Como:** Dentro da mesma transação que grava o crédito aceito (RT-03), chamar quest_registrar_tarefa(usuário, sistema_dono, tarefa_dono_id, tipo, concluida_em). Ela insere em quest_step_tarefas e recalcula current_step como o número de passos em ordem com a contagem atingida. A função não tem EXECUTE para authenticated.
- **Regra de negócio:** Só crédito aceito de tarefa com origem 'regra' ou 'atribuida' avança missão. O avanço parte do servidor, nunca do navegador.
- **Sistemas beneficiados:** Task Gifts V2, sistemas donos de tarefa via promo-tarefas
- **Depende de:** 233 (RT-11-07), bloco RT-03, bloco RT-04, 165 (C-02), 170 (C-07)
- **Pronto quando:** Com uma missão 'Fechar 10 cotações', 10 eventos tarefa.concluida v2 do tipo cotar_item com origem 'atribuida' levam o passo de 0 a 1. Um evento com origem 'propria' não muda nada. O mesmo evento reenviado não conta duas vezes.
- **Itens do inventário:** I122, I191, I32, I118

### 235. Recuar o passo quando a tarefa é reaberta ou cancelada  `RT-11-09`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Quando uma tarefa que contou para um passo é reaberta ou trocada de concluída para cancelada, a contagem dela sai do passo e a missão volta. Se a missão já tinha sido concluída e paga, a recompensa da missão é estornada pelo extrato e a missão volta a ficar em andamento. Assim um vai-e-volta não deixa prêmio de missão para trás.

- **De (Task Gifts):** nenhuma (o Task Gifts não tem recuo de etapa; quest_assignments.current_step em supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:43)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_por_tarefas.sql (ramo de estorno do consumidor do RT-03)
- **Como:** No mesmo ponto em que o RT-03 estorna o crédito da tarefa (tarefa.reaberta v1 e tarefa.cancelada v2 com versao_dono maior), apagar a linha de quest_step_tarefas daquela tarefa, recalcular current_step e, se completed_at estava preenchido, limpá-lo e lançar o estorno da chave quest + id.
- **Regra de negócio:** Reabertura volta o passo (C-09). A recompensa da missão só fica com quem mantém todas as tarefas concluídas.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 234 (RT-11-08), 236 (RT-11-10)
- **Pronto quando:** Reabrir 1 das 10 cotações recua o passo de 1 para 0. Numa missão já paga, o extrato mostra o estorno e o saldo da missão fica zero. Concluir a tarefa de novo devolve o passo e paga uma vez só.
- **Itens do inventário:** I122, I191

### 236. Concluir a missão no servidor só com todos os passos cumpridos  `RT-11-10`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** parcial

Hoje basta clicar 'Concluir missão' para receber XP e moedas, qualquer que seja a etapa atual. A missão passa a ser concluída e paga sozinha quando o último passo é cumprido. A boa parte é mantida: o crédito passa pelo extrato com chave única e uma segunda chamada devolve 'já creditado'.

- **De (Task Gifts):** supabase/migrations/20261230000000_economia_valor_no_servidor.sql:372-408 (complete_quest_assignment; não confere etapas em :386-391; EXECUTE para authenticated em :408); supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:78-84 (economy_reward_source 'quest'); src/services/profilesService.ts:264-270
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_por_tarefas.sql + src/services/profilesService.ts
- **Como:** Reescrever complete_quest_assignment como função interna, chamada por quest_registrar_tarefa quando current_step é igual ao total de passos e antes da data limite, revogando EXECUTE de authenticated. O ramo 'quest' de economy_reward_source passa a exigir também que todos os passos tenham a contagem atingida.
- **Regra de negócio:** Missão só é concluída e paga com todos os passos cumpridos por tarefas, uma única vez por atribuição. A recompensa da missão soma ao ponto de cada tarefa, sem substituí-lo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 234 (RT-11-08)
- **Pronto quando:** Logado como colaborador, chamar complete_quest_assignment é recusado. Com 9 de 10 tarefas, economy_reward_source('quest') não devolve linha. Na 10ª tarefa o extrato ganha um crédito 'quest' e reprocessar não cria um segundo.
- **Itens do inventário:** I32, I290, I292, I144

### 237. Criar a métrica 'tarefa_concluida' nas missões de departamento  `RT-11-11`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Nenhuma missão de departamento conta tarefa hoje: as métricas são de missão, kudos, trilha e check-in. A missão diária, semanal ou mensal passa a poder exigir 'concluir N tarefas', com filtro opcional por tipo de tarefa e por sistema dono, no período calculado no fuso de São Paulo que o banco já usa.

- **De (Task Gifts):** supabase/migrations/20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:2,5-20 (department_missions, metric_key livre); src/services/missionsService.ts:6-36 (tipos), 274-297 (incrementByMetricKey); src/services/questsService.ts:277-282 (quest_completed)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_departamento_tarefa.sql + src/services/missionsService.ts (tipos)
- **Como:** Criar a lista fechada de métricas (CHECK ou tabela) com 'tarefa_concluida' e adicionar em department_missions as colunas opcionais tarefa_tipo e sistema_dono. O tipo TypeScript DepartmentMission passa a ter esses campos, e o cálculo de período (mission_period) é reaproveitado sem mudança.
- **Regra de negócio:** Missão de departamento de tarefas conta só créditos aceitos de tarefa (C-02 e C-07), nunca tarefa própria.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 227 (RT-11-01), bloco RT-02
- **Pronto quando:** O admin cria a missão semanal 'Concluir 20 tarefas' com metric_key='tarefa_concluida'. Uma metric_key fora da lista é recusada pelo banco.
- **Itens do inventário:** I33, I150, I154, I206

### 238. Avançar a missão de departamento só pelo servidor, ao aceitar o crédito  `RT-11-12`

**Tipo:** portar_codigo · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o navegador pede o avanço da missão com o id da pessoa e o tamanho do incremento. Para tarefa, o avanço passa a partir só do processamento do evento no banco: cada crédito aceito soma 1 nas missões 'tarefa_concluida' ativas e o recuo acontece na reabertura dentro do mesmo período. O avanço segue o modelo decidido no RT-11-01: por padrão, cada pessoa do departamento avança com as tarefas aceitas do time.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:571-615 (ensure_mission_progress), 617-630 (open_mission_progress), 632-692 (advance_mission com incremento livre e progresso alheio em :595,:661); src/services/missionsService.ts:116-162,274-297; src/services/questsService.ts:277-282
- **Para:** task_gifts_v2/supabase/migrations/<nova>_missao_departamento_tarefa.sql (função interna chamada pelo consumidor do RT-03)
- **Como:** Criar a função interna mission_registrar_tarefa(usuário, sistema_dono, tarefa_dono_id, tipo, concluida_em), sem grant para authenticated. O período vem de concluida_em do evento, convertido para o fuso de São Paulo, e não de now() como em mission_period (fatos_da_economia:553-569). Assim um evento que chega atrasado não cai na semana errada. No modelo de time decidido no RT-11-01, a função avança o progresso de cada pessoa ativa do departamento do responsável. No modelo por pessoa, avança só o do responsável. Ela grava a tarefa em user_mission_tarefas com UNIQUE por progresso e tarefa e recalcula current_value e completed_at. A pública advance_mission passa a recusar 'tarefa_concluida' e perde a exceção que deixa escrever progresso alheio em 'quest_completed' (:661). Essa métrica passa a ser disparada pela conclusão do RT-11-10, no servidor.
- **Regra de negócio:** Nenhuma métrica de tarefa avança pelo navegador. Uma tarefa conta uma vez por período, e a reabertura dentro do período desconta.
- **Sistemas beneficiados:** Task Gifts V2, sistemas donos de tarefa via promo-tarefas
- **Depende de:** 237 (RT-11-11), bloco RT-03, bloco RT-04
- **Pronto quando:** Logado como colaborador, advance_mission(eu, 'tarefa_concluida', 50) é recusado. 20 créditos aceitos concluem a missão semanal de 20. Reabrir uma tarefa no mesmo período volta para 19 e tira o completed_at.
- **Itens do inventário:** I36, I154, I300, I152

### 239. Marcar o resgate da missão e creditar no mesmo passo do banco  `RT-11-13`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** parcial

As travas atuais do resgate ficam: só missão concluída, uma vez e só pelo dono. A falha que sai: hoje o banco marca 'resgatada' e só depois o navegador pede o XP e as moedas, então quem fecha a aba no meio fica sem prêmio. Sai também o caminho antigo que credita pelo navegador quando a função não existe.

- **De (Task Gifts):** supabase/migrations/20261232010000_missao_e_kudos_no_servidor.sql:29-66 (claim_mission_reward); supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:85-92 (ramo 'mission'); src/services/missionsService.ts:164-237 (crédito pedido depois pelo navegador e caminho antigo em :189-237)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_resgate_missao_atomico.sql + src/services/missionsService.ts (claimReward)
- **Como:** Fazer claim_mission_reward chamar economy_credit(usuário, 'mission', progress_id, 'xp' e 'coins') dentro da mesma transação do UPDATE condicional. Em claimReward, remover as chamadas addXp/addCoins depois da RPC e o ramo de fallback das linhas 189-237.
- **Regra de negócio:** Resgate de missão só se concluída, uma única vez e só pelo dono, com o prêmio creditado no mesmo instante em que fica marcada como resgatada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 238 (RT-11-12)
- **Pronto quando:** Uma chamada de claim_mission_reward deixa claimed=true e os dois lançamentos 'mission' no extrato. A segunda chamada falha sem novo lançamento. O arquivo missionsService.ts não chama mais addXp nem addCoins para missão.
- **Itens do inventário:** I37, I153, I206, I66

### 240. Adaptar o teste de banco de missões para o avanço por tarefas  `RT-11-14`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** parcial

Mantém os casos que já provam o resgate (sem conclusão, segundo resgate, progresso de outra pessoa, sem sessão) e acrescenta os casos novos. Assim cada brecha corrigida neste bloco fica provada e não volta sem aviso.

- **De (Task Gifts):** scripts/db-tests/missao-e-kudos.sql:1-41,85-96; scripts/db-tests/esquema-missao-kudos.sql:1-18; scripts/db-tests/rodar.sh
- **Para:** task_gifts_v2/scripts/db-tests/missao-por-tarefas.sql + esquema-missao-por-tarefas.sql (rodando no Postgres descartável)
- **Como:** Copiar a estrutura de missao-e-kudos.sql (blocos DO que só imprimem 'OK: ...' quando a falha esperada acontece) e acrescentar estes casos: crédito aceito avança o passo, tarefa própria não conta, mesma tarefa duas vezes conta uma vez, reabertura recua e estorna, conclusão exige todos os passos, colaborador sem UPDATE em quest_assignments, atribuição duplicada recusada, edição de etapas tudo ou nada, advance_mission de tarefa pelo navegador recusado e resgate atômico. Como rodar.sh aplica uma migration só por vez, criar um esquema-missao-por-tarefas.sql que já traga as migrations anteriores deste bloco, ou aceitar várias migrations. Como hoje nenhum workflow de .github/workflows roda scripts/db-tests, criar no ci.yml um passo que rode este teste e o missao-e-kudos.sql.
- **Regra de negócio:** Resgate só concluída, uma vez e pelo dono. O 'concluída' vem dos eventos de tarefa.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 230 (RT-11-04), 231 (RT-11-05), 235 (RT-11-09), 236 (RT-11-10), 239 (RT-11-13), bloco RT-12
- **Pronto quando:** scripts/db-tests/rodar.sh <migrations do bloco> missao-por-tarefas.sql esquema-missao-por-tarefas.sql imprime um 'OK: ...' para cada um dos 10 casos novos e termina sem erro. O missao-e-kudos.sql continua passando, e um passo novo do ci.yml roda os dois arquivos e falha se algum caso falhar.
- **Itens do inventário:** I66

### 241. Criar a contagem de tarefas e de missões concluídas a partir do extrato  `RT-11-15`

**Tipo:** portar_regra · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Hoje um número só mistura missões e tarefas, e a própria pessoa pode aumentá-lo. Passam a existir duas contagens separadas, derivadas de fatos e sem que ninguém possa digitá-las: tarefas com crédito aceito (do extrato de pontos) e missões concluídas (de quest_assignments).

- **De (Task Gifts):** supabase/migrations/20251212191618_c4be8585-0081-43e5-b20c-b46286802027.sql:12 (profiles.quests_completed); supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:323 e 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:297 (somam tarefa no mesmo contador)
- **Para:** task_gifts_v2/supabase/migrations/<nova>_contagem_tarefas_e_missoes.sql (view ou função na camada de pontos)
- **Como:** Criar a função contagem_conquistas(usuário) que devolve tarefas_concluidas (créditos aceitos de tarefa com valor > 0, menos os estornados) e missoes_concluidas (atribuições com completed_at), com grant de leitura só do próprio usuário ou de gestor e admin.
- **Regra de negócio:** O total de tarefas de uma pessoa é o que o extrato mostra como crédito aceito, sem tarefa própria e sem tarefa reaberta.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-03, 236 (RT-11-10)
- **Pronto quando:** Para um usuário de teste com 3 tarefas aceitas, 1 própria, 1 reaberta e 1 missão concluída, a função devolve tarefas_concluidas=2 e missoes_concluidas=1.
- **Itens do inventário:** I28, I83, I144

### 242. Trocar a fonte do churn, das trilhas, do coach e das telas no mesmo passo  `RT-11-16`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Três análises automáticas (risco de saída, recomendação de trilha e coach) e várias telas leem hoje profiles.quests_completed. Se o contador sumir sem trocar a fonte, os números param sem aviso. Todas passam a ler as duas contagens do RT-11-15 no mesmo PR.

- **De (Task Gifts):** supabase/functions/churn-prediction/index.ts:73,153; supabase/functions/trail-recommendations/index.ts:180; src/hooks/useAICoach.ts:167 (envia ao ai-coach); src/components/StatsGrid.tsx:333; src/pages/Profile.tsx:84,194; src/pages/ManagerDashboard.tsx:89,96; src/components/AnalyticsWidget.tsx:61,72; src/components/LiveLeaderboard.tsx:49; src/services/highPotentialService.ts:236,429; src/services/enpsService.ts:58
- **Para:** task_gifts_v2/supabase/functions/{churn-prediction,trail-recommendations}/index.ts + src/hooks/useAICoach.ts + telas listadas
- **Como:** Substituir a leitura de quests_completed pela chamada a contagem_conquistas: nas edges, uma consulta por lote; nas telas, um hook único useContagemConquistas. Os rótulos passam a mostrar 'Tarefas concluídas' e 'Missões concluídas' separados.
- **Regra de negócio:** Indicador de engajamento usa o total derivado do extrato, nunca um contador editável.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 241 (RT-11-15)
- **Pronto quando:** Os arquivos listados na origem não leem mais quests_completed: grep por 'quests_completed' em supabase/functions e src só encontra achievementsService.ts (sai no RT-11-18), profilesService.ts (sai no RT-11-17), o types.ts gerado e os testes. As três edges devolvem a mesma resposta com o dado novo num usuário de teste, e o painel do gestor mostra 'Tarefas concluídas' e 'Missões concluídas' separados.
- **Itens do inventário:** I83

### 243. Desligar o contador quests_completed e a função que deixa a pessoa somar  `RT-11-17`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Remove o contador que mistura missão com tarefa e que a própria pessoa podia aumentar quantas vezes quisesse. Depois disso não sobra nenhum número de conquista que o navegador consiga inflar, e nenhuma tela ou análise fica sem dado, porque todas já leem a contagem nova.

- **De (Task Gifts):** supabase/migrations/20261218000000_profiles_economia_rpcs.sql:176-199 (increment_quests_completed, EXECUTE para authenticated); src/services/questsService.ts:261; src/services/profilesService.ts:56 (select do perfil), 322-328; supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:323; supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:297; src/test/{achievementsService,profilesService,rpcAccess,highPotentialService}.test.ts e src/test/rankingDepartamentalPorPeriodo.test.tsx
- **Para:** task_gifts_v2/supabase/migrations/<nova>_remove_quests_completed.sql + src/services/{questsService,profilesService}.ts + testes citados
- **Como:** Remover a chamada incrementQuestsCompleted e o método do profilesService, e tirar quests_completed do select de profilesService.ts:56. Revogar e apagar increment_quests_completed. Tirar a soma de quests_completed de complete_task_score e complete_external_task, se ainda existirem após o RT-01. Apagar a coluna só depois que o RT-11-16 e o RT-11-18 tiverem trocado todos os leitores. Regenerar types.ts e ajustar os testes que montam perfil com quests_completed ou chamam a RPC.
- **Regra de negócio:** Contadores de conquista não são graváveis pelo cliente.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 242 (RT-11-16), 244 (RT-11-18), bloco RT-01
- **Pronto quando:** A função increment_quests_completed não existe mais no banco e profiles não tem a coluna quests_completed. grep por 'quests_completed' em src e supabase/functions (fora das migrations antigas) não encontra nada, e build e testes do front passam.
- **Itens do inventário:** I28, I83, I144

### 244. Separar as conquistas de missões das conquistas por tarefas aceitas  `RT-11-18`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje as conquistas de 1, 10 e 50 missões leem o contador misto e são disparadas pelo navegador. As de missão passam a contar só missões concluídas, e surgem conquistas próprias por tarefas atribuídas ou de regra concluídas, liberadas no servidor quando o crédito é aceito. Feito antes de desligar o contador antigo, nenhuma conquista para de ser liberada na troca.

- **De (Task Gifts):** src/services/achievementsService.ts:244-270 (checkQuestAchievements: 1ª, 10ª e 50ª lendo quests_completed); src/services/questsService.ts:284-289 (disparo pelo navegador); src/test/achievementsService.test.ts:190-191
- **Para:** task_gifts_v2/supabase/migrations/<nova>_conquistas_por_tarefa.sql + src/services/achievementsService.ts + src/test/achievementsService.test.ts
- **Como:** Criar as chaves 'tarefa_1/10/50/100' em achievements e a função interna conquistas_por_tarefa(usuário), chamada pelo consumidor do RT-03 depois do crédito aceito, com base em contagem_conquistas do RT-11-15. checkQuestAchievements passa a ler missoes_concluidas e a rodar no servidor junto com a conclusão do RT-11-10. O teste que fixa 'usa quests_completed do perfil' passa a cobrir a contagem nova.
- **Regra de negócio:** Marco de tarefa conta só crédito aceito de origem 'regra' ou 'atribuida', em contador próprio, separado do de missão.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 241 (RT-11-15), 236 (RT-11-10), bloco RT-03
- **Pronto quando:** A 10ª tarefa aceita libera 'tarefa_10' uma vez só. 10 tarefas próprias não liberam nada. Concluir a 1ª missão libera 'quest_first_complete' sem depender de clique. achievementsService.ts não lê mais quests_completed.
- **Itens do inventário:** I146

### 245. Ensinar o Quest Builder a dizer como cada passo se cumpre  `RT-11-19`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

O gestor passa a montar a missão escolhendo, em cada passo, quantas tarefas, de que tipo, de qual sistema e até quando. A prévia mostra ao colaborador 'Concluir 10 tarefas de cotação no Supply até 20/12'. O formulário, o seletor de ícone e a prévia continuam no Task Gifts e não vão ao promo-tarefas.

- **De (Task Gifts):** src/components/quest-builder/QuestStepEditor.tsx:1-180; src/components/quest-builder/QuestFormSections.tsx:36-211; src/components/quest-builder/QuestPreview.tsx:33-179; src/services/questsService.ts:31-115,161-179 (CRUD)
- **Para:** task_gifts_v2/src/components/quest-builder/* e src/services/questsService.ts
- **Como:** Trocar o campo de XP do editor de etapas (já tirado no RT-11-06) por quantidade, tipo (lista dos tipos de tarefa conhecidos dos contratos), sistema dono e data limite, e salvar via save_quest_steps do RT-11-05. O CRUD do questsService fica igual, só com os campos novos.
- **Regra de negócio:** Todo passo de missão tem critério de tarefa. Passo sem quantidade e tipo não é salvo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 233 (RT-11-07), 231 (RT-11-05), 232 (RT-11-06)
- **Pronto quando:** O gestor cria pela tela a missão 'Fechar 10 cotações na semana' com 1 passo (10 × cotar_item, Supply, até domingo). O banco grava os 4 campos e a prévia mostra o texto do critério.
- **Itens do inventário:** I118, I119, I133, I195, I135, I196, I136, I197

### 246. Trocar os botões de Minhas Missões pelo progresso que vem das tarefas  `RT-11-20`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

Os botões que deixavam a própria pessoa avançar e concluir a missão saem da tela. A página passa a mostrar '7 de 10 tarefas' em cada passo, com link para abrir a tarefa no sistema do time (onde o trabalho é feito, DD-88), e o aviso '+X XP' aparece quando o servidor conclui a missão. Os efeitos que rodavam no navegador (contador, missão de departamento, conquistas e notificação) saem do front.

- **De (Task Gifts):** src/pages/MinhasMissoes.tsx:1-199 (botões 'Concluir esta etapa' e 'Concluir missão' em :94-120); src/hooks/useQuests.ts:9-82 (leitura), 173-259 (useUpdateQuestProgress, useCompleteQuest); src/services/questsService.ts:204-293
- **Para:** task_gifts_v2/src/pages/MinhasMissoes.tsx, src/hooks/useQuests.ts, src/services/questsService.ts
- **Como:** Remover updateProgress, completeQuest, useUpdateQuestProgress e useCompleteQuest e os efeitos colaterais de questsService.ts:217-293. A página lê quest_step_tarefas por atribuição e a notificação 'quest_complete' passa a ser gravada pelo servidor no RT-11-10.
- **Regra de negócio:** O colaborador acompanha a missão, mas não declara o progresso.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 234 (RT-11-08), 235 (RT-11-09), 236 (RT-11-10), 245 (RT-11-19)
- **Pronto quando:** Em Minhas Missões não há botão de concluir. Concluir 10 tarefas cotar_item no Supply faz a missão aparecer concluída, sem clique, com notificação, e paga uma vez. Reabrir uma tarefa faz a barra recuar.
- **Itens do inventário:** I305, I191, I122, I125, I128, I307

### 247. Ajustar widgets, estatísticas e textos das missões ao avanço por tarefas  `RT-11-21`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

Os widgets do painel inicial, hoje sempre vazios, passam a mostrar as missões de tarefa do dia, da semana e do mês, com textos em português ('Recompensas disponíveis', 'Resgatar'). As estatísticas do gestor e da pessoa passam a mostrar passos cumpridos por tarefa e taxa de conclusão real. O código morto de avanço manual sai.

- **De (Task Gifts):** src/components/DailyQuests.tsx:13-251 (textos em inglês em :136 e :219); src/components/DepartmentMissions.tsx:26-264; src/hooks/useMissions.ts:14-108 (useUpdateMissionProgress sem chamador em :64-75); src/services/missionsService.ts:64-114; src/services/questsService.ts:298-325; src/components/manager/QuestStatsModal.tsx:21-116; src/pages/PersonalStats.tsx:63-77,127; src/lib/diaLocal.ts:8-52
- **Para:** task_gifts_v2/src/components/{DailyQuests,DepartmentMissions}.tsx, src/hooks/useMissions.ts, src/components/manager/QuestStatsModal.tsx, src/pages/PersonalStats.tsx
- **Como:** Manter a contagem até a virada do dia em São Paulo (diaLocal.ts) e as leituras de missão. Remover useUpdateMissionProgress, getOrCreateProgress e updateProgress sem uso. Renomear o useQuestStats local de PersonalStats para não colidir com o de useQuests.ts:76, e somar ao QuestStatsModal e ao getQuestStats a média de passos cumpridos.
- **Regra de negócio:** Painel e estatísticas mostram só progresso que veio de tarefa aceita.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 238 (RT-11-12), 239 (RT-11-13), 246 (RT-11-20)
- **Pronto quando:** Com uma missão semanal 'tarefa_concluida' ativa, o widget do departamento mostra 'x de 20' atualizado após um crédito aceito. Não há texto em inglês nos dois widgets e grep por useUpdateMissionProgress não encontra nada.
- **Itens do inventário:** I156, I157, I207, I208, I124, I141, I201, I163, I151, I152, I155, I158, I150

### 248. Registrar o que fica só no Task Gifts e o que não entra neste bloco  `RT-11-22`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

Deixa escrito, com o motivo de cada um, que lista e cartão de missões do gestor, busca global de missões, ícone, prévia, auditoria de missão e testes de front ficam no Task Gifts e não vão ao promo-tarefas: são tela de jogo, e o promo-tarefas já tem prévia de tarefa, histórico (tarefa_eventos) e busca (etapa 38, A-38). Desafios semanais e missões de mentoria ficam fora, porque não contam tarefa. Na auditoria, as ações declaradas e nunca gravadas passam a ser gravadas pelas funções novas ou saem dos filtros.

- **De (Task Gifts):** src/components/manager/QuestsList.tsx:16-150; src/components/manager/QuestCard.tsx:16-152; src/pages/ManagerDashboard.tsx:223-306; src/components/GlobalSearch.tsx:67,113-117,146-147,180; src/components/search/destinosDaBusca.ts:95; src/services/auditService.ts:12-16,184-203; src/test/missionsService.test.ts:1-371; src/test/missionClaimRpc.test.ts:1-67; src/test/sequenciaDasMissoesDiarias.test.tsx:1-65; src/test/diaLocal.test.ts:1-55; supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:40-51 (desafios semanais); supabase/migrations/20251213150249_671a194d-3559-428d-b0f0-ffbc991d82de.sql:141-149 (mentoria)
- **Para:** doc do ecossistema (Task_Gifts_V2.md, seção Missões) + src/services/auditService.ts e filtros de auditoria do Task Gifts
- **Como:** Escrever a seção no doc do ecossistema com a tabela item → fica no Task Gifts / descartado → motivo. Em auditService, manter quest_created/completed, ligar quest_assigned e quest_updated às funções do RT-11-04 e do RT-11-05 e tirar quest_deleted dos filtros se ninguém gravar. Os testes de front de missões continuam no Task Gifts e são atualizados no RT-11-21.
- **Regra de negócio:** Missão é jogo no Task Gifts. O trabalho e o histórico da tarefa ficam no promo-tarefas do sistema do time (DD-88).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 230 (RT-11-04), 231 (RT-11-05), 247 (RT-11-21), bloco RT-13
- **Pronto quando:** O doc do ecossistema lista os itens I139, I142, I143, I159, I199, I200, I210, I372 e I373 com destino e motivo. Os filtros de auditoria só oferecem ações que aparecem gravadas no banco.
- **Itens do inventário:** I139, I199, I200, I142, I210, I143, I159, I372, I373, I307, I118


---

## Bloco RT-12 — Testes a portar e a reescrever: casos de borda do consumidor, teste de banco e testes de tela do motor

_Efeito no negócio: prova automática de que evento repetido não credita duas vezes, que penalidade nunca fica negativa nem vem do navegador e que o checklist respeita a ordem. Para o Task Gifts: adaptar os testes de banco das travas de penalidade, origem 'task' recusada do navegador, resgate de missão uma vez, liga semanal somando só o extrato; transformar as simulações de cartas, chefão e guerra em bateria do consumidor de tarefa.concluida/cancelada/reaberta; testes do extrato, do resumo (recusada não conta, nulo vale zero), da taxa no prazo e do peso por dificuldade; 'conclusão repetida não repete efeito'. Para o promo-tarefas: testes de checklist sequencial, criação atômica, edição por autor, limites de validação, link da busca e relatório de abandono. Descartar com motivo os testes de cargo, de pontuação/penalidade manual mortos, do construtor em 3 etapas, da guarda de descarte, do perfil, do bingo, os E2E e o harness descartável (o promo-tarefas tem o seu)._

### 249. Descartar o banco de teste descartável do Task Gifts para os testes de tarefa e adotar o do promo-tarefas  `RT-12-01`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Nenhum teste novo de tarefa ou de pontos por tarefa vai usar o rodar.sh do Task Gifts. O promo-tarefas já tem um banco de teste melhor: dois bancos, aplica o SQL duas vezes e roda os testes das edges e as bancadas. Assim fica uma única forma de provar regra de tarefa no ecossistema.

- **De (Task Gifts):** scripts/db-tests/rodar.sh:1-37; scripts/db-tests/README.md:1-81
- **Para:** nenhum (decisão registrada no doc do ecossistema; os testes novos de tarefa usam /home/user/promo-tarefas/scripts/testar-banco.sh:1-104)
- **Como:** Registrar no doc do ecossistema que o rodar.sh continua só para os testes de loja, liga e ponto, que não são de tarefa, e não é apagado. Os testes de tarefa e de pontos por tarefa passam a rodar no harness do promo-tarefas (RT-12-02). Quando RT-12-12 estiver verde e RT-01/RT-05 apagarem task_scores e apply_task_penalty, tirar também as partes de tarefa dos testes SQL que o rodar.sh executa: forjas-criticas.sql:8, 30-35, 78-90 e 104-110, e esquema-forjas-criticas.sql:29-53. Sem isso, esses testes continuam verdes em cima de um esquema mínimo próprio, protegendo uma função que não existe mais.
- **Regra de negócio:** Teste de regra de tarefa roda sempre num banco descartável com o SQL real do kit, nunca no banco de produção.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas
- **Depende de:** bloco RT-00
- **Pronto quando:** O doc do ecossistema diz onde rodam os testes de tarefa. Nenhum arquivo novo de teste de tarefa chama scripts/db-tests/rodar.sh. Os testes atuais de loja e liga seguem verdes com o rodar.sh.
- **Itens do inventário:** I67, I363

### 250. Estender o testar-banco.sh do promo-tarefas para rodar também o SQL e os testes do sistema que o copia  `RT-12-02`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Hoje o harness do promo-tarefas só aplica o SQL do próprio kit. Ele passa a aceitar, além do kit, o SQL e a pasta de testes do sistema hospedeiro. O vendor-sync copia o script. Assim o Task Gifts prova a camada de pontos sobre a mesma caixa de entrada que vai receber os eventos de verdade, e qualquer outro sistema (Zapp, DP) pode fazer o mesmo.

- **De (Task Gifts):** scripts/db-tests/rodar.sh:9-37 (só a ideia: esquema mínimo + migration + arquivo de teste)
- **Para:** promo-tarefas scripts/testar-banco.sh e scripts/vendor-sync.mjs; Task Gifts supabase/tests/pontos-tarefa/ e package.json (script test:pontos)
- **Como:** Acrescentar ao testar-banco.sh duas variáveis opcionais, SQL extra e pasta de testes do hospedeiro. Elas são aplicadas depois do kit, duas vezes, dentro de aplicar_modelos (:16-25). A pasta edge/testes e as bancadas (:27-43) passam a rodar só quando existem, porque o hospedeiro não as recebe. Incluir testar-banco.sh e scripts/db/auth-stub.sql (o motor local depende dele, :87) em SCRIPTS_COPIADOS do vendor-sync.mjs (:47). Criar no Task Gifts o script test:pontos apontando para supabase/tests/pontos-tarefa/.
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2, Zapp Web V2, todos os sistemas que copiam o kit
- **Depende de:** 249 (RT-12-01), bloco RT-02
- **Pronto quando:** No promo-tarefas, testar-banco.sh sem as variáveis se comporta como antes (os testes atuais passam). No Task Gifts, npm run test:pontos sobe os dois bancos, aplica o kit e a migration de pontos duas vezes e roda pelo menos um teste de exemplo.
- **Itens do inventário:** I67, I363

### 251. Descartar os testes de cargos, modelos e da pontuação/penalidade manual mortas  `RT-12-03`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Esses testes só conferem o nome da chamada ao banco, com o banco simulado. Os ganchos de pontuação não têm tela e task_scores está vazia. O teste de penalidade ainda trata como certo que o navegador diga quem aplicou a penalidade, que é a falha S01. Nada disso protege a regra nova.

- **De (Task Gifts):** src/test/positionsService.test.ts:45-289 (cargos 45-102, modelos 103-146, cargo do usuário 147-193, pontuações 194-233, penalidades 234-289); src/test/acaoDestrutivaConfirma.test.tsx:1-61; src/test/cargoDialogoTela.test.tsx:1-54
- **Para:** nenhum (apagar junto com o módulo em RT-01/RT-05)
- **Como:** Apagar os blocos 45-289 junto com positionsService e as telas de cargo quando RT-01/RT-05 removerem o módulo. Antes, guardar as linhas 290-344, que viram o roteiro de RT-12-16. Registrar no doc, como lembrete do que NÃO fazer, que a penalidade nunca recebe o autor pelo navegador e nunca é chamada pelo app.
- **Regra de negócio:** Penalidade de atraso nasce só do evento tarefa.atrasada processado no servidor; quem aplica nunca é informado pelo navegador.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-01, bloco RT-05
- **Pronto quando:** Os arquivos acaoDestrutivaConfirma, cargoDialogoTela e os blocos 45-289 de positionsService.test.ts não existem mais, e npm test segue verde. O doc do ecossistema traz o lembrete sobre S01.
- **Itens do inventário:** I42, I106, I314, I329, I330

### 252. Descartar como fonte de tarefa os testes do construtor de quest, da guarda de descarte, do serviço de quest, da atribuição e do perfil  `RT-12-04`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A quest fica como jogo no Task Gifts (DD-88) e não vira tarefa. O promo-tarefas já tem o formulário de nova tarefa testado e a proteção contra perder o que não foi salvo. Atribuir trabalho é função do promo-tarefas. O contador de quests do perfil pode ser inflado pelo próprio usuário (S34), então não serve de modelo.

- **De (Task Gifts):** src/test/questBuilderEtapas157.test.tsx:77-136; src/test/questBuilderDescarte.test.tsx:75-151; src/test/questsService.test.ts:61-150; src/test/atribuirQuest.test.tsx:43-55; src/test/profilesService.test.ts:346-361,405-416; src/test/questBuilderRascunho149.test.tsx:44-119
- **Para:** nenhum (ficam no Task Gifts como testes do jogo de quest; não são portados)
- **Como:** Não copiar nada. Marcar no inventário que os equivalentes são NewTaskDialog.criacao.test.tsx:80-190, NewTaskDialog.descarte.test.tsx:149-191 e o responsavel_id do modelo (promo_tarefas_modelo.sql:362). Os testes continuam rodando no Task Gifts enquanto a tela de quest existir.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-00
- **Pronto quando:** O inventário registra cada um desses arquivos como 'não portar', com o equivalente no promo-tarefas. Nenhum desses testes aparece copiado no promo-tarefas.
- **Itens do inventário:** I340, I342, I336, I345, I347, I148

### 253. Descartar os testes do bingo, do formulário de webhook task.completed e os ponta a ponta  `RT-12-05`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

A 'tarefa' do bingo é uma casa da cartela (insufficient_tasks), não trabalho de alguém. O teste de webhook só marca 'task.completed' num formulário. Os testes ponta a ponta cobrem login, loja, trilhas, PWA e 404, e nenhum deles cobre tarefa ou pontos. O ponta a ponta de tarefa já existe no promo-tarefas (bancada-corrente.ts), e o elo com o Task Gifts fica em RT-13.

- **De (Task Gifts):** src/test/bingoRpc.simulation.test.ts:251-265; src/test/bingo.simulation.test.ts:1-164; src/test/webhookCriacaoReplace.test.tsx:34-39; tests/e2e/smoke.spec.ts; tests/e2e/happy-paths.spec.ts:18-50; tests/e2e/autenticado.spec.ts:33-40; tests/auth-flow.spec.ts
- **Para:** nenhum (o teste de webhook muda junto com a lista de eventos em RT-01)
- **Como:** Não portar nada. Quando RT-01 tirar 'task.completed' da lista de eventos de webhook, ajustar o preencherFormulario de webhookCriacaoReplace.test.tsx:34-39 para um evento que continua existindo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-01
- **Pronto quando:** webhookCriacaoReplace.test.tsx passa sem citar task.completed depois de RT-01. O inventário marca o bingo e os testes ponta a ponta como 'não é tarefa', com o motivo.
- **Itens do inventário:** I57, I364

### 254. Escrever a regra de pontos por evento como função pura com simulação de semente fixa  `RT-12-06`

**Tipo:** portar_regra · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A decisão 'este evento credita, debita, estorna ou não faz nada' vira uma função sem banco. Assim dá para testar milhares de combinações em segundos. É o mesmo estilo que já pegou erros de borda nos jogos, agora aplicado ao contrato v2 do promo-tarefas.

- **De (Task Gifts):** src/lib/cardPackTriggers.ts:1-22,83-92; src/lib/bossAutoHooks.ts:1-20,133-150
- **Para:** Task Gifts camada de pontos: src/lib/pontosTarefa.ts + src/test/pontosTarefa.simulation.test.ts
- **Como:** Adaptar o padrão espelho TS + gerador aleatório com semente fixa: entrada = estado atual da tarefa no extrato + evento tarefa.concluida/cancelada/reaberta/atrasada; saída = lançamento (tipo, valor, motivo, chave). Ler os nomes de campo do contrato (contratos/eventos/tarefa.concluida/v2.json), nunca de status inventado.
- **Regra de negócio:** Ponto só nasce na mudança para concluída com origem regra ou atribuída; própria ou sem origem dá linha zero; reaberta estorna; vale o maior versao_dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-03
- **Pronto quando:** pontosTarefa.ts exporta uma função pura que cobre os quatro tipos de evento. A simulação roda com semente fixa e dá o mesmo resultado em duas execuções. Nenhum campo usado deixa de existir no contrato v2.
- **Itens do inventário:** I357

### 255. Transformar a simulação das cartas na matriz de transições do consumidor de tarefa.concluida/cancelada/reaberta  `RT-12-07`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Prova automática de que o ponto só nasce quando a tarefa passa a concluída e nunca num reprocessamento, que reabrir devolve exatamente o que foi pago e que cancelar depois de concluir zera. É o teste que impede pagar duas vezes (S09).

- **De (Task Gifts):** src/test/cardPackTriggers.simulation.test.ts:20-61,164-182
- **Para:** Task Gifts camada de pontos: src/test/pontosTarefa.simulation.test.ts
- **Como:** Trocar os 25 pares de status por todos os pares (evento anterior, evento novo) entre nenhum/concluída/cancelada/reaberta, cruzados com as origens regra/atribuída/própria/ausente. Manter os casos 'linha sem id não paga' (sem tarefa_dono_id ou sem dp_colaborador_id) e a chave única tarefa:{id}:v{versao}.
- **Regra de negócio:** Concluída (regra/atribuída) credita uma vez; reaberta estorna o mesmo valor; cancelada não credita e, depois de concluída, estorna; sem responsável ninguém pontua.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 254 (RT-12-06), bloco RT-02, bloco RT-03
- **Pronto quando:** A matriz cobre todas as combinações de evento e origem e passa. Retirar a checagem de chave na função faz o teste ficar vermelho no caso 'reprocessar não paga de novo'.
- **Itens do inventário:** I353, I117, I241, I316

### 256. Portar do chefão a bateria de reenvio aleatório e o caso do golpe em dobro  `RT-12-08`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O mesmo lote de eventos é entregue centenas de vezes, embaralhado, e o saldo final tem de ser sempre o mesmo. Também entra o caso que nenhum teste cobria: dois caminhos (tela e gatilho) tentando pagar a mesma tarefa com chaves diferentes.

- **De (Task Gifts):** src/test/bossAutoHooks.simulation.test.ts:88-111,157-174
- **Para:** Task Gifts camada de pontos: src/test/pontosTarefa.simulation.test.ts
- **Como:** Copiar o laço de 500 replays com semente fixa trocando os status pelos eventos v2 com versao_dono fora de ordem. Copiar o caso 'no prazo declarado depois do prazo não ganha' como 'atraso_horas_uteis > 0 não ganha bônus de prazo'. Criar o caso novo: duas origens de disparo para a mesma tarefa geram uma linha só, porque a chave é por tarefa e não por caminho.
- **Regra de negócio:** Uma tarefa paga no máximo uma vez por versão, qualquer que seja o caminho ou a ordem de chegada; atraso maior que zero tira o bônus de prazo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 255 (RT-12-07)
- **Pronto quando:** 500 replays embaralhados terminam com o mesmo extrato. O caso do golpe em dobro passa com uma linha só. Atraso de 1 hora útil não gera bônus de prazo.
- **Itens do inventário:** I354, I117

### 257. Levar da guerra só a regra 'atraso desconhecido não dá bônus' e travar o teste no contrato real  `RT-12-09`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Hoje o teste da guerra passa porque monta o evento com o status 'completed', que não existe, e por isso confirma o defeito do gatilho. A bateria nova monta os eventos só com os campos do contrato v2 e prova que a regra de pontos não depende de nenhum campo de fora dele. Assim um campo inventado, como 'status', não muda o resultado nem esconde um defeito.

- **De (Task Gifts):** src/test/warAutoHooks.simulation.test.ts:166-212,257-283
- **Para:** Task Gifts camada de pontos: src/test/pontosTarefa.simulation.test.ts e teste de jogos de RT-10
- **Como:** Não copiar os eventos. Levar só os casos 'concluída com atraso pontua conclusão, mas não pontualidade' e 'atraso ausente (tarefa sem prazo) não dá bônus'. Os eventos de teste são gerados e validados contra contratos/eventos/tarefa.concluida/v2.json, como ponte.test.ts:151-170 faz com a tarefa sem prazo.
- **Regra de negócio:** Evento sem atraso medido (tarefa sem prazo) conta como concluída, mas nunca ganha bônus de prazo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 255 (RT-12-07), bloco RT-10
- **Pronto quando:** Todo evento de teste passa no validador do contrato v2 (conferirContrato, como em ponte.test.ts). Somar um campo extra 'status' ao evento dá exatamente o mesmo lançamento que o evento sem ele. A tarefa sem prazo concluída (sem atraso_horas_uteis) gera conclusão e nenhum bônus. Tarefa concluída com atraso_horas_uteis > 0 gera conclusão sem bônus de prazo.
- **Itens do inventário:** I355, I241

### 258. Portar o teste 'conclusão repetida não repete efeito' e criar o caso 'efeito interrompido no meio'  `RT-12-10`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quando o mesmo evento chega duas vezes, o colaborador não ganha pontos duas vezes nem recebe dois avisos, e o combo, o contador e a conquista não sobem de novo. Caso novo: se o processamento cai depois do crédito e antes do aviso, a nova tentativa completa o que faltou sem pagar outra vez.

- **De (Task Gifts):** src/test/questCreditadaUmaVez.test.ts:63-92; src/test/missionClaimRpc.test.ts:51-57
- **Para:** Task Gifts camada de pontos: supabase/tests/pontos-tarefa/efeitos-uma-vez.test.ts
- **Como:** Adaptar a ordem verificada (crédito, extrato, contador, aviso, missão, conquista) para o processador do evento_inbox. A 2ª entrega só confirma o recebimento. Para o caso novo, forçar uma falha no passo do aviso e reprocessar. O lado do recebedor já está provado em promo-tarefas edge/testes/idempotencia.test.ts:105-114.
- **Regra de negócio:** Cada efeito colateral de uma tarefa concluída roda uma única vez por chave de evento, mesmo com reenvio ou falha no meio.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 250 (RT-12-02), bloco RT-02, bloco RT-03
- **Pronto quando:** Entregar o mesmo evento 2 vezes deixa 1 crédito e 1 aviso. Com falha forçada no aviso, o reprocessamento termina com 1 crédito e 1 aviso.
- **Itens do inventário:** I147, I337, I315, I240

### 259. Rodar a mesma matriz de cenários contra o SQL real no banco descartável  `RT-12-11`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O espelho em TypeScript pode copiar o defeito do SQL, como aconteceu na guerra. Aqui cada cenário gerado pela função pura é enviado ao processador SQL de verdade, e o extrato gravado tem de bater com o previsto. Assim não fica uma regra no teste e outra no banco.

- **De (Task Gifts):** src/lib/cardPackTriggers.ts:66-92 (espelho TS sem chamador) x supabase/migrations/20260728123140_…sql:40-55 (gatilho SQL nunca conferido)
- **Para:** Task Gifts camada de pontos: supabase/tests/pontos-tarefa/espelho-x-banco.test.ts
- **Como:** Usar os geradores com semente de RT-12-07/08 para produzir N sequências de eventos, publicar cada uma na caixa de entrada do banco descartável e comparar linha a linha o extrato gravado com a saída de pontosTarefa.ts. É o mesmo padrão de promo-tarefas edge/testes/ponte.test.ts:85, que confere as horas úteis no banco.
- **Regra de negócio:** A regra de pontos tem uma só verdade: o que a função pura prevê é o que o banco grava.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 250 (RT-12-02), 255 (RT-12-07), 256 (RT-12-08)
- **Pronto quando:** Pelo menos 200 sequências de semente fixa dão extrato idêntico no banco e na função. Mudar o valor de um caso só no SQL deixa o teste vermelho.
- **Itens do inventário:** I357, I316

### 260. Fazer o desafio semanal 'ação do PDI' avançar só pela tarefa concluída, no servidor  `RT-12-12`

**Tipo:** portar_regra · **Reaproveitamento:** adaptar · **Estado:** a fazer

Hoje o desafio promete 70 XP por concluir uma ação de PDI e nunca paga. Com a troca, o consumidor de tarefa concluída avança o desafio quando a tarefa é do tipo acao_pdi e foi atribuída por outra pessoa. O navegador perde a permissão de avançar desafio.

- **De (Task Gifts):** supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:40-51 (semente do desafio 'pdi') e :453-530 (advance_challenge com incremento livre para authenticated); src/services/autoChallengesService.ts:6,123-133,222-240; src/hooks/useAutoChallenges.ts:18-27 (mutação sem chamador); src/components/AutoChallengesWidget.tsx:37
- **Para:** camada de pontos do Task Gifts (consumidor de tarefa.concluida)
- **Como:** Dentro do consumidor (RT-03-11), depois do crédito novo, chamar uma versão interna de advance_challenge('pdi', 1) com a chave do evento. Revogar o EXECUTE de authenticated na função pública ou exigir origem de servidor.
- **Regra de negócio:** Ação de PDI criada para si mesma não avança o desafio. Uma tarefa avança no máximo um desafio, uma vez.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 67 (RT-03-11), 152 (RT-07-06)
- **Pronto quando:** Teste de banco: tarefa acao_pdi concluída avança o desafio uma vez, mesmo com o evento repetido; set role authenticated + advance_challenge é recusado.
- **Itens do inventário:** NOVO-05

### 261. Fazer o relatório executivo mensal contar as ações de postmortem pelo motor de tarefas  `RT-12-13`

**Tipo:** integrar · **Reaproveitamento:** adaptar · **Estado:** a fazer

A diretoria continua recebendo no dia 1 o total, as concluídas e as atrasadas das ações de incidente, agora contadas pelas tarefas do tipo acao_postmortem. Sem isso, o número de atrasadas cai para zero no mês da troca e o alerta mensal deixa de soar.

- **De (Task Gifts):** supabase/migrations/20260712222455_cdcbc232-1f35-4c6c-9c2c-0e4bf903e241.sql:16-18,106-115,137,160-162 (generate_executive_monthly_report conta postmortem_actions); 20260712222801_f2380764-d126-47be-b005-692d6449061f.sql:26,41-47 (aviso aos admins usa action_items_overdue); src/pages/ExecutiveMonthlyReport.tsx:35-37,190-196,210-218,256,409-415; job exec-monthly-report-generation em 20261228120000_cron_jobs_e_leaderboard_cache.sql:153-154
- **Para:** sistema dono do monitoramento (função do relatório) lendo os agregados de tarefas do promo-tarefas
- **Como:** Trocar o bloco 'Action items' da função por uma consulta ao espelho ou aos agregados do motor, filtrando o tipo acao_postmortem e o vínculo com postmortems do mês. A regra de atraso passa a ser a do motor (prazo em horas úteis vencido e tarefa aberta).
- **Regra de negócio:** Ação atrasada é tarefa aberta com prazo vencido, contada pela mesma régua do motor.
- **Sistemas beneficiados:** sistema dono do monitoramento, Task Gifts V2, promo-tarefas
- **Depende de:** 157 (RT-07-11), 162 (RT-07-16)
- **Pronto quando:** Gerar o relatório em banco descartável com 3 tarefas acao_postmortem (1 feita, 1 atrasada, 1 no prazo) dá 3/1/1; o aviso aos admins sobe para 'atenção' quando há atrasada.
- **Itens do inventário:** NOVO-03

### 262. Adaptar o teste de banco do resgate de missão para a missão ligada a conjunto de tarefas  `RT-12-14`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

A recompensa de uma missão como 'feche 10 cotações na semana' só sai uma vez, só para o dono e só quando a meta foi batida com tarefas que pontuaram de verdade. Reabrir uma tarefa antes do resgate tira o progresso.

- **De (Task Gifts):** scripts/db-tests/missao-e-kudos.sql:8-41,85-96; src/test/missionClaimRpc.test.ts:40-57; src/test/missionsService.test.ts:61-371
- **Para:** Task Gifts camada de pontos: supabase/tests/pontos-tarefa/missao-de-tarefas.test.ts
- **Como:** Repetir os 4 casos: não concluída recusa com 22023, concluída resgata uma vez, progresso alheio recusa, sem sessão recusa com 28000. Acrescentar: o progresso conta só créditos aceitos de tarefa dentro do período calculado no servidor, e uma reabertura que derruba o progresso abaixo da meta bloqueia o resgate (complementa etapa 172/C-09).
- **Regra de negócio:** Missão de tarefas resgata uma vez, só pelo titular, só com meta batida por créditos aceitos no período do servidor.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 250 (RT-12-02), bloco RT-11
- **Pronto quando:** Os 6 casos passam. O segundo resgate devolve 22023 e o saldo não muda.
- **Itens do inventário:** I360, I352, I240

### 263. Adaptar o teste da liga semanal para provar que o ponto de tarefa entra no ranking uma vez só  `RT-12-15`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Quando o ponto de tarefa for lançado no extrato com tipo próprio, ele entra sozinho no ranking semanal. Este teste garante que entra uma vez, que o estorno da reabertura sai da semana e que nada vindo do navegador infla o ranking.

- **De (Task Gifts):** scripts/db-tests/liga-xp-no-servidor.sql:15-136
- **Para:** Task Gifts camada de pontos: supabase/tests/pontos-tarefa/liga-com-tarefas.test.ts
- **Como:** Reaproveitar os casos 1-6 (500000 do cliente ignorado; soma só do extrato; recalcular 3 vezes não soma; semana antiga não entra; não-admin não recalcula outro; sem sessão recusa), trocando o crédito de XP genérico pelo lançamento de tarefa. Acrescentar o caso 'crédito + estorno na mesma semana somam zero'.
- **Regra de negócio:** O ranking semanal soma só lançamentos do extrato do servidor, cada lançamento de tarefa uma vez, com estorno descontado.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 250 (RT-12-02), bloco RT-04
- **Pronto quando:** Os 7 casos passam. Recalcular a liga 3 vezes deixa o weekly_xp igual ao da 1ª vez.
- **Itens do inventário:** I361

### 264. Transformar os testes da estatística de tarefas em testes do extrato e do resumo de pontos  `RT-12-16`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O resumo que o colaborador vê no extrato tem de bater com as linhas. Cancelada ou reprovada não conta como concluída, valor nulo vale zero, quem não tem tarefa vê tudo zerado e uma reabertura aparece como duas linhas que somam zero.

- **De (Task Gifts):** src/test/positionsService.test.ts:290-344
- **Para:** Task Gifts camada de pontos: testes do extrato e do resumo (etapa 175/C-12), src/test/extratoTarefas.test.ts
- **Como:** Copiar os casos 'rejeitada não conta' (311), 'nulo conta zero' (320), 'sem tarefas tudo zerado' (328) e 'erro propaga' (339), trocando os estados por done/cancelled + reaberta do promo-tarefas. Acrescentar 'própria aparece com valor zero e motivo'. A contagem segue a lógica de kpis() (workItemAggregates.ts:270-299), sem copiar código.
- **Regra de negócio:** Resumo = soma das linhas do extrato; cancelada não é concluída; nulo vale zero; estorno anula o crédito; própria aparece com zero.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** bloco RT-04
- **Pronto quando:** Os 6 casos passam contra o resumo do extrato, e nenhum deles lê task_scores.
- **Itens do inventário:** I105, I236, I331

### 265. Adaptar os testes da taxa de entrega no prazo para ler o extrato em horas úteis  `RT-12-17`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

O indicador 'entrega no prazo' do painel de potencial passa a vir das tarefas concluídas do ecossistema, medido em horas úteis, e não do is_late em horas corridas de uma tabela vazia. Sem dado, mostra 0 e nunca inventa um número.

- **De (Task Gifts):** src/test/highPotentialService.test.ts:159-173
- **Para:** Task Gifts camada de pontos: src/test/highPotentialService.test.ts (casos novos lendo o extrato) e indicador de RT-10
- **Como:** Manter os 2 casos (3 de 4 = 75%; sem tarefa = 0) trocando task_scores pelas linhas de conclusão do extrato. Acrescentar: tarefa criada para si mesma não entra na taxa, atraso_horas_uteis = 0 conta como no prazo e tarefa sem prazo fica fora do denominador.
- **Regra de negócio:** Taxa no prazo = concluídas com atraso 0 em horas úteis ÷ concluídas com prazo, sem tarefas próprias; sem dado a taxa é 0.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-10, bloco RT-04
- **Pronto quando:** Os 5 casos passam e o serviço não consulta mais task_scores.
- **Itens do inventário:** I317, I335

### 266. Levar o teste do peso por dificuldade e o do teto de XP para o peso por tipo de tarefa e o teto de pontos  `RT-12-18`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Uma tarefa mais pesada vale mais. Um tipo de tarefa que ninguém classificou não quebra a conta nem cai calado num peso padrão: vai para a lista 'a classificar'. Nenhum valor absurdo vira ponto, porque acima do teto o valor é cortado e a linha do extrato diz por quê.

- **De (Task Gifts):** src/test/competencyService.test.ts:71-90; src/test/validacaoQuestBuilderForm.test.ts:31-34
- **Para:** Task Gifts camada de pontos: src/test/pontosTarefa.peso.test.ts (etapas 169/C-06 e 170/C-07)
- **Como:** Copiar a ideia dos dois casos (peso crescente; dificuldade desconhecida ou nula não quebra) para a tabela de pesos por tipo de tarefa. Em vez do padrão 'easy', o caso exige uma entrada na lista de classificar. Do teste de XP máximo vem o caso 'valor acima do teto é cortado com motivo acima do teto'.
- **Regra de negócio:** Tipo desconhecido vai para classificação e não pontua calado; nenhum lançamento passa do teto por tarefa e por dia.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-03, bloco RT-04
- **Pronto quando:** Os 4 casos passam. Um tipo novo gera uma linha na lista de classificar, e um valor acima do teto gera lançamento no teto com o motivo 'acima do teto'.
- **Itens do inventário:** I349, I344

### 267. Registrar que o checklist de módulo de trilha é treinamento e trocar 'tarefas' por 'itens'  `RT-12-19`

**Tipo:** documentar · **Reaproveitamento:** descartar · **Estado:** a fazer

Marcar um item de estudo numa trilha não gera tarefa, prazo nem penalidade. Fica escrito para ninguém tentar ligar trilha ao motor, e a tela troca a palavra para não confundir com as tarefas de verdade.

- **De (Task Gifts):** src/components/lms/ModuleViewer.tsx:545-600 (ChecklistModule, texto na :568, progresso por itens marcados); src/components/trails/TrailModuleEditor.tsx; src/pages/TrailDetail.tsx
- **Para:** doc do ecossistema (fronteira) e texto da tela no Task Gifts
- **Como:** Anotar a fronteira no anexo e mudar o texto da :568 para 'Marque todos os itens para avançar'.
- **Regra de negócio:** Checklist de treinamento não é tarefa.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 13 (RT-00-13)
- **Pronto quando:** Anexo atualizado e texto trocado, com o teste de tela do módulo verde.
- **Itens do inventário:** NOVO-20

### 268. Levar para o teste da regra de pacote os casos de prazo do NR-1 e do 9-box  `RT-12-20`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Garante que um risco crítico do NR-1 nunca gere plano com prazo maior que um risco moderado, e que um pacote não fique pela metade quando algo falha. Isso protege a empresa num prazo que é legal, não só de gestão.

- **De (Task Gifts):** src/test/nr1ActionPlan.simulation.test.ts:14-51 (prazo coerente em todos os graus, monotonia, entrada inválida); src/services/nr1RiskService.ts:76-120 (RISK_LEVEL_DEADLINE_DAYS, nr1PlanDeadlineDays); src/test/pdiGeneratorService.test.ts:24-87 (quadrante inválido, falha sem ação solta)
- **Para:** promo-tarefas sql/testes (teste de banco da regra de pacote)
- **Como:** Transformar os laços da simulação em casos de banco: para cada nível de risco, abrir o pacote e conferir o prazo das tarefas; simular a falha no meio e conferir que nenhuma tarefa do pacote ficou.
- **Regra de negócio:** Prazo do plano NR-1: crítico 30, alto 60, moderado 90 dias; pacote é tudo ou nada.
- **Sistemas beneficiados:** promo-tarefas, sistema dono de clima/NR-1 (RT-07-01)
- **Depende de:** 150 (RT-07-04), 151 (RT-07-05), RT-07-17
- **Pronto quando:** O testar-banco.sh do promo-tarefas roda os casos de 4 níveis de risco e 9 quadrantes e o caso 'falha no meio', todos verdes.
- **Itens do inventário:** NOVO-06

### 269. Escrever os testes de edição por autor e dos limites de validação da tela de modelos de tarefa  `RT-12-21`

**Tipo:** portar_teste · **Reaproveitamento:** só a ideia · **Estado:** a fazer

Um coordenador não altera o modelo de outro, a não ser que seja administrador. Um modelo que não existe mostra erro com caminho de volta, e não um formulário vazio. Os limites do formulário (título mínimo, número máximo de itens no checklist, prazo positivo) recusam o valor com mensagem clara em vez de salvar lixo.

- **De (Task Gifts):** src/test/questBuilderEdicao.test.tsx:93-135; src/test/validacaoQuestBuilderForm.test.ts:20-46
- **Para:** promo-tarefas src/components/tasks/__tests__/ModelosTarefa.edicao.test.tsx e edge/testes/modelo.test.ts (RLS da regra/modelo), tela da etapa 33/A-33
- **Como:** Usar na futura tela de modelos (A-33) os roteiros de questBuilderEdicao.test.tsx: salvar no mesmo id (94-112), id inexistente com caminho de volta (114-121) e 'de outro time não edita, a menos que seja admin' (123-135). Usar o roteiro de limites (validacaoQuestBuilderForm.test.ts:25-44) com os campos do modelo: título mínimo, máximo de itens no checklist, SLA positivo. No banco, um caso de RLS sobre tarefa_modelos: authenticated que não é coordenador do time dono não consegue INSERT nem UPDATE, e o coordenador consegue. Hoje regras_tarefa só tem SELECT para authenticated (sql:1128), então um teste sobre ela passaria sem provar nada.
- **Regra de negócio:** Modelo de tarefa (tarefa_modelos, A-33) só é criado ou alterado pela coordenação do time dono do modelo, pela ação 'Robôs/Configurar' do promo-acessos, ou pelo administrador. Os demais só leem. Valores fora do limite são recusados antes de gravar.
- **Sistemas beneficiados:** promo-tarefas, todos os sistemas que copiam o kit
- **Depende de:** bloco RT-05, bloco RT-08
- **Pronto quando:** Os casos de tela e o caso de RLS em tarefa_modelos passam. Um modelo de outro time abre só para leitura para quem não é coordenador desse time nem administrador. Dar UPDATE em tarefa_modelos a qualquer authenticated deixa o caso de RLS vermelho.
- **Itens do inventário:** I239, I344, I148

### 270. Tirar das histórias do Storybook os exemplos que simulam tarefa  `RT-12-22`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

O catálogo visual do Task Gifts para de mostrar tarefa como coisa do Task Gifts. Quem desenhar tela nova não vai copiar um toast de 'tarefa concluída' que, pela DD-88, só existe no extrato de pontos.

- **De (Task Gifts):** src/stories/feedback/Notifications.stories.tsx:67,85; src/stories/components/Card.stories.tsx:56-57; src/stories/components/Progress.stories.tsx:66; src/stories/data-display/Charts.stories.tsx:135; src/stories/data-display/StatsAndTables.stories.tsx:117,240; src/stories/mobile/MobileComponents.stories.tsx:91,139-157; src/stories/feedback/EmptyAndErrorStates.stories.tsx:77
- **Para:** Task Gifts V2 (src/stories)
- **Como:** Trocar os textos para exemplos neutros ou de missão e extrato ('Pontos por tarefa: +50') e apagar a lista de tarefas do exemplo mobile.
- **Regra de negócio:** No Task Gifts, 'tarefa' só aparece como origem de pontos.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 13 (RT-00-13), 170 (RT-08-08)
- **Pronto quando:** grep por 'tarefa' em src/stories retorna só textos de extrato; o Storybook compila.
- **Itens do inventário:** NOVO-19

### 271. Portar as baterias de entrada hostil e do aviso de recompensa para o processador e o aviso de pontos por tarefa  `RT-12-23`

**Tipo:** portar_teste · **Reaproveitamento:** adaptar · **Estado:** a fazer

Um evento de tarefa malformado ou com valor absurdo nunca derruba o processamento nem vira ponto: é descartado ou cortado, e os outros eventos da fila seguem. O aviso 'você ganhou/perdeu X pontos pela tarefa Y' sai uma vez por lançamento, sempre diz o motivo (concluída, estorno da reabertura, atraso, própria sem ponto) e nunca é montado para um lançamento sem tarefa ou sem pessoa.

- **De (Task Gifts):** src/test/warAutoHooks.simulation.test.ts:92-161 (invariantes em 900 cenários, entradas hostis, normalizeAmount); src/test/cardPackNotifications.simulation.test.ts:13-66 (payload válido, chave de aviso única e determinística, tamanho absurdo normalizado, origem desconhecida recusada, motivo explicado)
- **Para:** Task Gifts camada de pontos: src/test/pontosTarefa.simulation.test.ts (entrada hostil na função pura de RT-12-06) e src/test/avisoPontosTarefa.test.ts (aviso ao colaborador pelo lançamento de tarefa)
- **Como:** Adaptar o gerador de eventos hostis da guerra para eventos v2 com tarefa_dono_id ou dp_colaborador_id que não são uuid, versao_dono 0 ou negativo, atraso_horas_uteis negativo ou NaN e tipo vazio: a função pura devolve 'nenhum lançamento' sem lançar exceção, e o valor sai sempre inteiro entre 0 e o teto de RT-12-18. Do cardPackNotifications, levar a chave de aviso determinística por lançamento (mesma entrada, mesma chave; 1000 lançamentos, 1000 chaves), a recusa de linha sem id ou de origem desconhecida e a regra 'cada tipo de lançamento explica o motivo', trocando as origens de pacote pelos tipos de lançamento de tarefa.
- **Regra de negócio:** Evento de tarefa inválido nunca gera ponto nem interrompe a fila; todo aviso de pontos por tarefa sai uma vez por lançamento e diz o motivo.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 254 (RT-12-06), 266 (RT-12-18), bloco RT-03
- **Pronto quando:** 900 eventos hostis com semente fixa passam pela função sem exceção, e nenhum gera lançamento fora de 0..teto. 1000 lançamentos geram 1000 chaves de aviso distintas, e o mesmo lançamento gera sempre a mesma chave. Lançamento sem tarefa_dono_id ou sem pessoa não gera aviso. Cada tipo de lançamento tem um texto de motivo próprio.
- **Itens do inventário:** I117, I316

### 272. Ligar as duas baterias ao CI e publicar o mapa caso de negócio → teste  `RT-12-24`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Fecha o bloco com prova contínua. Toda mudança no Task Gifts ou no promo-tarefas roda os testes que garantem: evento repetido não credita duas vezes, penalidade nunca é negativa nem vem do navegador e o checklist respeita a ordem. O dono consulta numa tabela qual teste protege cada regra.

- **De (Task Gifts):** nenhuma
- **Para:** Task Gifts .github/workflows/ci.yml (job test:pontos); CI do promo-tarefas (testar-banco.sh + vitest); doc do ecossistema (mapa de cobertura dos testes de tarefa)
- **Como:** Acrescentar o job test:pontos ao ci.yml do Task Gifts. No promo-tarefas, criar um job novo em .github/workflows/kit-ci.yml que roda scripts/testar-banco.sh com PROMO_TAREFAS_MOTOR=local ou docker. Hoje o CI só roda 'bun run verificar' (vitest + checagens), e nenhum workflow chama testar-banco.sh: os testes de banco e as bancadas não rodam em PR. Escrever no doc do ecossistema a tabela regra → arquivo:linha do teste. Fazer uma prova de quebra: remover a trava de duplicata numa branch e ver o CI ficar vermelho.
- **Regra de negócio:** Nenhuma regra de pontos ou de checklist entra em produção sem teste automático que a proteja.
- **Sistemas beneficiados:** Task Gifts V2, promo-tarefas, todos os sistemas que copiam o kit
- **Depende de:** 255 (RT-12-07), 256 (RT-12-08), 257 (RT-12-09), 258 (RT-12-10), 259 (RT-12-11), 102 (RT-04-18), 54 (RT-02-18), 262 (RT-12-14), 263 (RT-12-15), 264 (RT-12-16), 265 (RT-12-17), 266 (RT-12-18), 146 (RT-06-20), 269 (RT-12-21), 183 (RT-08-21), 271 (RT-12-23)
- **Pronto quando:** O kit-ci do promo-tarefas tem um job que roda testar-banco.sh e fica verde. O CI do Task Gifts tem o job test:pontos verde. A branch de prova sem a trava de duplicata fica vermelha nos dois. O mapa no doc lista cada regra com o teste que a protege.
- **Itens do inventário:** I316, I357


---

## Bloco RT-13 — Distribuição via vendor-sync, Zapp 'Minhas tarefas', Task Gifts como último elo, verificação e desligamento do legado

_Efeito no negócio: tudo o que foi aproveitado chega igual a todos os sistemas e o legado de tarefa do Task Gifts é desligado sem perder ponto de ninguém. Publicar nova versão do promo-tarefas (motor SQL, contratos, edges, front) com changelog, levar por vendor-sync com trava de hash a cada sistema e conferir que nenhum sistema copiou código do Task Gifts direto. Ligar no evento_destinos de cada sistema dono o destino Task_Gifts_V2 assinando tarefa.concluida v2, cancelada v2, reaberta v1 e atrasada v1, e o Zapp 'Minhas tarefas' (RB-026, etapa 37 A-37) com o aviso de pontos; RB-190 destravado. Ensaio ponta a ponta por sistema (tarefa própria sem ponto, atribuída com ponto, atrasada com débito, cancelada com estorno), comparação dos textos de prêmio com o que acontece de verdade. Por fim, desligar task_scores, task_penalties antigas, o enum próprio, as RLS abertas de gestor, gatilhos updated_at e índices de tarefa e positionsService, com confirmação de que não há dado a migrar e rota de volta documentada._

### 273. Fechar a lista do que entra na nova versão do promo-tarefas  `RT-13-01`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de publicar, lista cada coisa do Task Gifts que foi levada para o motor (checklist, aprovação, recorrência por cargo, telas, testes) ou para a camada de pontos, com a PR onde entrou. Efeito: o dono vê de uma vez o que foi aproveitado e nenhuma regra fica perdida no meio do caminho.

- **De (Task Gifts):** nenhuma (consolida as entregas dos blocos RT-02 a RT-12)
- **Para:** promo-tarefas: lista de PRs da versão no CHANGELOG.md (novo) + doc do ecossistema ECOSSISTEMA/sistemas/Task_Gifts_V2.md
- **Como:** Cruza os itens I<n> do inventário com as PRs fundidas em adm01-debug/promo-tarefas depois da 0.15.1 e no Task Gifts. Item sem PR fica marcado 'pendente' e trava a publicação, ou sai da versão com o motivo escrito.
- **Regra de negócio:** Uma regra de tarefa só existe num lugar: no promo-tarefas (trabalho) ou na camada de pontos do Task Gifts (pontos), nunca nos dois (DD-88).
- **Sistemas beneficiados:** promo-tarefas, Task Gifts V2
- **Depende de:** bloco RT-02, bloco RT-03, bloco RT-04, bloco RT-05, bloco RT-06, bloco RT-07, bloco RT-08, bloco RT-09, bloco RT-10, bloco RT-11, bloco RT-12
- **Pronto quando:** Cada item do inventário marcado como aproveitar tem uma PR fundida; os de descarte têm o motivo escrito; não sobra nenhum item 'pendente' sem decisão.

### 274. Publicar a nova versão do promo-tarefas com changelog em português claro  `RT-13-02`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Gera a versão nova (ex.: 0.16.0) do motor SQL, contratos, edges e front, com um changelog que diz primeiro o efeito no negócio de cada mudança. Também corrige um desencontro real: VERSION diz 0.15.1 e package.json ainda diz 0.10.0.

- **De (Task Gifts):** nenhuma
- **Para:** promo-tarefas: VERSION, package.json (campo version), manifesto/<nova>.json via scripts/gerar-manifesto.mjs, contratos/compat.lock.json, CHANGELOG.md (novo)
- **Como:** Sobe VERSION e package.json juntos, roda `node scripts/gerar-manifesto.mjs` para gravar o hash de cada arquivo da versão e escreve o CHANGELOG.md por blocos (Para quem faz tarefa / Para quem pontua / Para a TI), citando as PRs da RT-13-01.
- **Regra de negócio:** Toda mudança no módulo chega aos sistemas só por versão publicada com manifesto. Ninguém edita a cópia local.
- **Sistemas beneficiados:** promo-tarefas, todos os sistemas donos, Zapp Web V2, Task Gifts V2
- **Depende de:** 273 (RT-13-01)
- **Pronto quando:** VERSION e package.json mostram a mesma versão; manifesto/<nova>.json existe e `npm run check:manifesto` passa; o CHANGELOG.md tem a seção da versão com efeito no negócio de cada item.

### 275. Descartar a tabela de avaliações 360 sem uso como fonte de tarefa  `RT-13-03`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Deixa escrito que a tarefa de 360 nasce só do pedido com prazo (feedback_requests). A tabela de avaliações por ciclo fica de fora e é apagada se estiver vazia. Assim evita dois avisos para a mesma avaliação.

- **De (Task Gifts):** supabase/migrations/20251225225354_ec3c2c74-d17b-41fd-a580-34d15f079b99.sql:48-61 (feedback_evaluations com status pending e reminder_sent_at); src/services/feedbackService.ts:226-376 (só usa feedback_cycles, nunca feedback_evaluations)
- **Para:** doc do ecossistema (anexo de tarefas) e migration de limpeza do sistema dono do 360
- **Como:** Contar as linhas em produção. Se der zero, registrar o descarte no anexo e incluir o DROP na limpeza da RT-07-16; se houver linhas, juntar à RT-07-14.
- **Regra de negócio:** Uma avaliação 360 gera no máximo uma tarefa para quem avalia.
- **Sistemas beneficiados:** sistema dono do 360 (RT-07-01), promo-tarefas
- **Depende de:** 147 (RT-07-01), 159 (RT-07-13)
- **Pronto quando:** Contagem de produção anotada; anexo atualizado; nenhuma regra ou migração de tarefa lê feedback_evaluations.
- **Itens do inventário:** NOVO-07

### 276. Rodar o portão completo e o teste de banco na versão publicada  `RT-13-04`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de levar a versão a qualquer sistema, prova que ela passa em todas as checagens: isolamento, contratos, manifesto, tipos, scripts e testes de tela e de banco, inclusive os casos portados do Task Gifts no RT-12. Efeito: nenhum sistema recebe versão quebrada.

- **De (Task Gifts):** nenhuma
- **Para:** promo-tarefas: `npm run verificar` e `npm run test:banco` (scripts/testar-banco.sh)
- **Como:** Roda os dois comandos no commit da tag e anexa a saída à PR da versão. Teste vermelho volta para o bloco de origem, e a versão não segue.
- **Sistemas beneficiados:** promo-tarefas, todos os sistemas donos
- **Depende de:** 274 (RT-13-02), 38 (RT-02-02), bloco RT-12
- **Pronto quando:** `npm run verificar` e `npm run test:banco` terminam com saída 0 no commit marcado com a versão, e a saída está anexada à PR.

### 277. Definir quem recebe a versão e quais pastas cada sistema leva  `RT-13-05`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Monta a tabela sistema por sistema: os donos de tarefa levam tudo (src, edges, migration-modelo), o Zapp leva tela e eventos, e o Task Gifts leva só o kit de eventos para receber, sem tela nem tabela de tarefa. Efeito: o Task Gifts não volta a ser sistema de tarefa por engano.

- **De (Task Gifts):** nenhuma
- **Para:** doc do ecossistema: tabela 'Adoção do promo-tarefas por sistema' em ECOSSISTEMA/anexos/TAREFAS-KANBAN-CALENDARIO.md; promo-tarefas scripts/vendor-sync.mjs (opção --pastas)
- **Como:** Usa a opção --pastas do vendor-sync (scripts/vendor-sync.mjs:4-8 e a tabela PASTAS em :38-46) para fixar o conjunto de cada sistema. A opção escolhe pasta inteira: `sql` copia os três modelos juntos, motor incluído. Por isso o Task Gifts recebe só `--pastas=edge/_shared/promo-tarefas,edge/eventos-inbox`, e o sql/promo_eventos_modelo.sql entra à mão como migration dele. Anota a ordem de entrega: Zapp primeiro, depois os donos, por fim o Task Gifts.
- **Regra de negócio:** DD-88: cada time faz tarefa no próprio sistema; o Task Gifts só recebe o fato pontuável.
- **Sistemas beneficiados:** Zapp Web V2, Task Gifts V2, todos os sistemas donos
- **Depende de:** 276 (RT-13-04), bloco RT-00
- **Pronto quando:** A tabela lista cada sistema com as pastas, a ordem e o dono técnico. A linha do Task Gifts tem só edge/_shared/promo-tarefas e edge/eventos-inbox, sem src, sem sql e sem as edges tarefas-*.

### 278. Levar a versão ao Zapp por vendor-sync com trava de hash  `RT-13-06`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

O Zapp recebe primeiro, porque é onde a pessoa vê 'Minhas tarefas' e os avisos. Com a trava, qualquer edição local da cópia reprova o CI. Efeito: o Zapp mostra exatamente o mesmo comportamento de tarefa que os outros sistemas.

- **De (Task Gifts):** nenhuma
- **Para:** Zapp Web V2: src/vendor/promo-tarefas/, supabase/functions/_shared/promo-tarefas, .promo-tarefas.lock, scripts/check-promo-tarefas.mjs no CI
- **Como:** Roda `node scripts/vendor-sync.mjs <raiz-do-zapp> --pastas=<conjunto da RT-13-05>`, aplica a migration-modelo na versão do Zapp e liga `node scripts/check-promo-tarefas.mjs --kit` no CI do Zapp.
- **Sistemas beneficiados:** Zapp Web V2
- **Depende de:** 277 (RT-13-05)
- **Pronto quando:** O .promo-tarefas.lock do Zapp aponta a versão nova; o CI roda check-promo-tarefas sem hash_divergente nem kit_atrasado; editar um arquivo da cópia faz o CI falhar.

### 279. Levar a versão a cada sistema dono por vendor-sync com trava de hash  `RT-13-07`

**Tipo:** distribuir · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Cada sistema que tem time fazendo tarefa recebe a mesma versão, inclusive o checklist, a aprovação, a recorrência por cargo e as telas trazidas do Task Gifts. Efeito: tudo o que foi aproveitado chega igual a todos, sem cópia à mão.

- **De (Task Gifts):** nenhuma
- **Para:** cada sistema dono listado na tabela da RT-13-05 (a lista sai de ECOSSISTEMA/sistemas/, não desta etapa): src/vendor/promo-tarefas/, edges, supabase/promo-tarefas/, .promo-tarefas.lock
- **Como:** Uma PR de adoção por sistema: vendor-sync, migration com a versão do sistema, check-promo-tarefas --kit no CI. Sistema que ainda está em versão antiga recebe kit_atrasado até atualizar.
- **Sistemas beneficiados:** todos os sistemas donos
- **Depende de:** 278 (RT-13-06)
- **Pronto quando:** Todos os sistemas da tabela RT-13-05 têm .promo-tarefas.lock na versão nova e o CI verde com check-promo-tarefas --kit; a contagem 'sistemas na versão nova / total' é 100%.

### 280. Levar ao Task Gifts só o kit de eventos, sem tabela nem tela de tarefa  `RT-13-08`

**Tipo:** distribuir · **Reaproveitamento:** descartar · **Estado:** a fazer

O Task Gifts passa a ter o recebedor de eventos do ecossistema, com conferência de contrato, mas não ganha o motor de tarefa nem a tela. A ficha de tarefa antiga (task_scores) não é recriada: do Task Gifts só fica o lançamento de pontos ligado à chave do evento. Efeito: o Task Gifts não volta a ser um sistema de tarefa.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:49-81 (task_scores, o segundo cadastro de tarefa que não é levado)
- **Para:** Task Gifts V2: supabase/functions/_shared/promo-tarefas (kit), migration com sql/promo_eventos_modelo.sql, .promo-tarefas.lock
- **Como:** Roda `node scripts/vendor-sync.mjs <raiz-do-task-gifts> --pastas=edge/_shared/promo-tarefas,edge/eventos-inbox`. A edge eventos-inbox é o recebedor que grava em evento_inbox sem duplicar, e o _shared sozinho não recebe nada. Copia o sql/promo_eventos_modelo.sql como migration com a versão do Task Gifts e configura PROMO_EVENTOS_WEBHOOK_SECRETS e PROMO_EVENTOS_CONTRATO=exigir. Confere que o Task Gifts não tem src/vendor/promo-tarefas, nem supabase/promo-tarefas, nem a tabela tarefas.
- **Regra de negócio:** O Task Gifts não guarda tarefa: guarda só o fato pontuado (sistema_dono + tarefa_dono_id + versao_dono).
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 279 (RT-13-07), bloco RT-02
- **Pronto quando:** O .promo-tarefas.lock do Task Gifts lista só edge/_shared/promo-tarefas e edge/eventos-inbox. Não existe public.tarefas no banco do Task Gifts. Existe public.evento_inbox. Um evento assinado de teste enviado à edge eventos-inbox grava 1 linha, e o reenvio não grava a segunda. check-promo-tarefas --kit passa.
- **Itens do inventário:** I242

### 281. Conferir que nenhum sistema copiou código de tarefa do Task Gifts direto  `RT-13-09`

**Tipo:** verificar · **Reaproveitamento:** descartar · **Estado:** a fazer

Procura em cada sistema restos copiados do Task Gifts: task_scores, completeTaskScore, TaskCompletionStatus, status on_time/late/rework, xp_penalty, bitrix_task_id. Efeito: garante que o reaproveitamento passou pelo promo-tarefas ou pela camada de pontos, e não virou cópia solta que ninguém mantém.

- **De (Task Gifts):** src/services/positionsService.ts:56-78 (tipo TaskScore); src/lib/cardPackTriggers.ts:69; src/lib/bossAutoHooks.ts:122; src/integrations/supabase/types.ts:13245-13250
- **Para:** cada sistema dono e o Zapp (busca no código); promo-tarefas scripts/check-integracao.mjs como apoio
- **Como:** Busca em src/ e supabase/ de cada repositório só os nomes que são do Task Gifts: task_scores, task_penalties, completeTaskScore, complete_task_score, apply_task_penalty, TaskCompletionStatus, task_completion_status, xp_penalty e 'on_time'. bitrix_task_id e 'late' solto ficam de fora, porque os sistemas podem ter id do Bitrix legítimo da migração e 'late' casa com template. Também roda check-promo-tarefas --kit. Cada achado vira PR que troca a cópia pela cópia vendor ou pelo evento.
- **Regra de negócio:** Reaproveitar é levar para o promo-tarefas ou para a camada de pontos, nunca copiar em cada sistema.
- **Sistemas beneficiados:** todos os sistemas donos, Zapp Web V2
- **Depende de:** 279 (RT-13-07)
- **Pronto quando:** Relatório por sistema com 0 ocorrências fora de src/vendor/promo-tarefas e de supabase/functions/_shared/promo-tarefas; toda ocorrência encontrada tem PR fundida.
- **Itens do inventário:** I93, I1

### 282. Conferir em produção o espelho de pontos e o extrato com estorno no Task Gifts  `RT-13-10`

**Tipo:** verificar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Antes de ligar os destinos, confirma que o Task Gifts já tem o necessário: uma linha por tarefa com chave sistema+tarefa+versão, sem colunas do Bitrix; um extrato que aceita débito e estorno; e o atraso recebido pronto do dono. Efeito: o primeiro evento real já cai no lugar certo e nunca paga duas vezes.

- **De (Task Gifts):** src/services/positionsService.ts:56-78 (TaskScore: xp_earned, coins_earned, xp_penalty, is_late, late_hours); supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-63 (economy_grants, UNIQUE e CHECK amount >= 0)
- **Para:** Task Gifts V2 camada de pontos (espelho do fato recebido + economy_grants com kind 'task', débito e estorno) entregue nos blocos RT-02/RT-03/RT-04
- **Como:** Lê as migrations aplicadas em produção e confere três coisas: a chave única do espelho; o economy_grants aceitando estorno (valor com sinal ou lançamento de estorno no lugar do CHECK amount >= 0); e a FK de usuário. Não aceita coluna bitrix_* nem recálculo de atraso.
- **Regra de negócio:** Cada fato de tarefa paga no máximo uma vez (chave única); reabrir ou cancelar gera estorno explícito; vale o evento de maior versao_dono.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-02, bloco RT-03, bloco RT-04, 164 (C-01), 165 (C-02)
- **Pronto quando:** Em produção: inserir duas vezes o mesmo fato de teste deixa 1 linha; um estorno de teste fica registrado no extrato; a tabela de espelho não tem coluna bitrix_*.
- **Itens do inventário:** I6, I38, I93

### 283. Ligar o destino Task_Gifts_V2 no evento_destinos de cada sistema dono  `RT-13-11`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Executa sistema por sistema a configuração descrita na etapa 164: uma linha Task_Gifts_V2 com a URL do recebedor e os tipos tarefa.concluida v2, tarefa.cancelada v2, tarefa.reaberta v1 e tarefa.atrasada v1. Sem essa linha, a varredura de atraso não publica nada. Efeito: os pontos passam a nascer do trabalho real de todos os sistemas.

- **De (Task Gifts):** nenhuma (o Task Gifts não tem receptor hoje; as entradas do Bitrix foram removidas na PR #54)
- **Para:** evento_destinos de cada sistema dono (promo-tarefas sql/promo_eventos_modelo.sql:27-47) + segredo PROMO_EVENTOS_TASK_GIFTS em cada sistema
- **Como:** Um insert por sistema na tabela evento_destinos, com segredo_env no prefixo PROMO_EVENTOS_ e nome_chave 'ativa'. Depois confere que a outbox despacha e que a entrega recebe resposta 2xx do Task Gifts.
- **Regra de negócio:** O Task Gifts recebe direto do sistema dono, não pelo Zapp (contratos/eventos/tarefa.concluida/v2.json:5).
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos
- **Depende de:** 280 (RT-13-08), 282 (RT-13-10), 164 (C-01)
- **Pronto quando:** Cada sistema dono tem a linha Task_Gifts_V2 ativa com os 4 tipos; uma tarefa de teste concluída em cada um chega à caixa de entrada do Task Gifts com o sistema_dono certo.

### 284. Pôr no ar o 'Minhas tarefas' do Zapp com a versão nova e todas as origens  `RT-13-12`

**Tipo:** integrar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Liga em produção a tela construída na etapa 37, agora alimentada pelos mesmos eventos que vão ao Task Gifts: cada pessoa vê num lugar só as tarefas de todos os sistemas. Esta etapa não reconstrói a tela: só faz a adoção, liga o destino e confere. Efeito: o colaborador deixa de procurar tarefa sistema por sistema.

- **De (Task Gifts):** nenhuma
- **Para:** Zapp Web V2: tela 'Minhas tarefas' (etapa 37 A-37, cartão RB-026 em ECOSSISTEMA/anexos/PLANO-REPLICACAO-BITRIX.md:104) + destino Zapp_Web_V2 no evento_destinos de cada dono
- **Como:** Cadastra o destino Zapp_Web_V2 em cada dono com os tipos tarefa.* que a etapa 37 assina e marca o RB-026 como entregue no doc. Confere o seletor de origem com usuários que têm tarefa em 3 sistemas.
- **Regra de negócio:** A tarefa própria aparece normalmente, mas não pontua.
- **Sistemas beneficiados:** Zapp Web V2, todos os sistemas donos
- **Depende de:** 278 (RT-13-06), 283 (RT-13-11), 37 (A-37)
- **Pronto quando:** Um usuário de teste com tarefas em 3 sistemas vê as 3 em 'Minhas tarefas' com o selo certo; o RB-026 está marcado como entregue no doc do ecossistema.

### 285. Mostrar no Zapp o aviso de pontos ganhos ou perdidos por tarefa  `RT-13-13`

**Tipo:** integrar · **Reaproveitamento:** só a ideia · **Estado:** a fazer

A ideia do aviso imediato vem do Task Gifts, mas muda de lugar: o aviso nasce quando o Task Gifts lança os pontos ao ler o evento, e não no clique da tela. A pessoa recebe 'você ganhou X pontos pela tarefa Y' ou 'perdeu X por atraso', com link para o extrato. Efeito: retorno na hora sem a tela de tarefa precisar saber de pontos.

- **De (Task Gifts):** src/hooks/usePositions.ts:181-189 (toast '+X XP' / 'penalidade de -X XP'); src/services/questsService.ts:262-275 e src/services/notificationsService.ts:131 (aviso de missão concluída com XP)
- **Para:** Task Gifts camada de pontos (publica o aviso ao lançar) + Zapp central de avisos (DD-80) e cartão de 'Minhas tarefas'
- **Como:** Usa o evento de aviso de pontos criado no RT-09 (ex.: pontos.lancados v1, dono Task_Gifts_V2, destino Zapp). Se o RT-09 não o tiver registrado, registra aqui em contratos/registro.json. No Zapp, mostra o valor no cartão da tarefa pela chave sistema_dono + tarefa_dono_id.
- **Regra de negócio:** Tarefa própria não gera aviso de pontos; estorno gera aviso de estorno; o aviso fora do expediente vai para a próxima hora útil.
- **Sistemas beneficiados:** Zapp Web V2, Task Gifts V2
- **Depende de:** bloco RT-09, 283 (RT-13-11), 284 (RT-13-12)
- **Pronto quando:** Concluir no prazo uma tarefa atribuída gera 1 aviso no Zapp com o valor igual ao do extrato; tarefa própria não gera aviso; reenviar o evento não gera segundo aviso.
- **Itens do inventário:** I180, I299

### 286. Destravar o cartão RB-190 e corrigir a documentação da assinatura  `RT-13-14`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** decisão pendente do dono

Reescreve o RB-190 para o caminho escolhido: o Task Gifts lê direto de cada sistema dono, e não 'do Zapp numa assinatura única'. Com isso o cartão deixa de depender do RB-026. Com a DEC-15 confirmada, o cartão passa de 'travado' para 'entregue'. Efeito: a documentação deixa de mandar a TI construir um caminho errado.

- **De (Task Gifts):** nenhuma
- **Para:** doc do ecossistema: anexos/PLANO-REPLICACAO-BITRIX.md:327 (RB-190), anexos/TAREFAS-KANBAN-CALENDARIO.md:291, sistemas/Task_Gifts_V2.md
- **Como:** Edita os três trechos citando a RT-13-11 como prova e registra a data em que o dono confirmou a DEC-15 (vinda do RT-00). No RB-190 também troca a frase "`task_scores` troca `bitrix_task_id` por sistema + tarefa" por 'task_scores é apagada (RT-13-27); os pontos ficam no extrato pela chave do evento'.
- **Regra de negócio:** Quem emite tarefa.* é o sistema dono da tarefa; o Zapp não reemite eventos que não são dele.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2
- **Depende de:** bloco RT-00, 283 (RT-13-11)
- **Pronto quando:** RB-190 marcado como entregue, sem a dependência do RB-026 e sem mandar manter task_scores. TAREFAS-KANBAN-CALENDARIO.md:291 não diz mais 'vinda do Zapp'. DEC-15 registrada como confirmada.

### 287. Escrever o roteiro de ensaio ponta a ponta com o resultado esperado em pontos  `RT-13-15`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Define, para cada sistema dono, os quatro casos de teste com usuário, tarefa, prazo e o valor esperado no extrato: tarefa própria sem ponto, atribuída com ponto, atrasada com débito e cancelada com estorno. Efeito: o dono aprova o resultado antes de ligar de verdade, sem precisar ler código.

- **De (Task Gifts):** nenhuma
- **Para:** doc do ecossistema: roteiro de ensaio em ECOSSISTEMA/sistemas/Task_Gifts_V2.md (seção 'Ensaio de pontos por tarefa')
- **Como:** Planilha por sistema com colunas 'faço isto', 'espero ver no Task Gifts', 'espero ver no Zapp' e 'vi'. Os valores esperados saem da tabela de faixas do RT-04.
- **Regra de negócio:** Tarefa criada para si mesma não gera ponto nem penalidade; prazo só muda por quem criou ou pelo chefe do responsável.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos, Zapp Web V2
- **Depende de:** bloco RT-04, 283 (RT-13-11)
- **Pronto quando:** O roteiro cobre os 4 casos para cada sistema da RT-13-05, com valor esperado numérico, e está aprovado pelo dono.

### 288. Ensaiar a tarefa própria em cada sistema e provar que não gera ponto  `RT-13-16`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Em cada sistema, uma pessoa cria uma tarefa para si mesma e a conclui com atraso. O evento chega com origem 'propria' e o Task Gifts registra o recebimento, mas não lança crédito nem débito. Efeito: ninguém infla os próprios pontos criando tarefa para si.

- **De (Task Gifts):** nenhuma
- **Para:** cada sistema dono + Task Gifts (caixa de entrada e extrato)
- **Como:** Segue o roteiro da RT-13-15 e confere a caixa de entrada (1 linha) e o extrato (0 linhas). Também confere que a varredura de atraso não debita tarefa própria.
- **Regra de negócio:** Origem 'propria' ou ausente não dá ponto nem penalidade (contratos/eventos/tarefa.concluida/v2.json).
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos
- **Depende de:** 287 (RT-13-15)
- **Pronto quando:** Em todos os sistemas: 1 linha na caixa de entrada, 0 lançamentos no extrato, 0 avisos de pontos no Zapp.

### 289. Ensaiar a tarefa atribuída concluída no prazo e provar o crédito único  `RT-13-17`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Um chefe atribui uma tarefa e a pessoa a conclui no prazo. O Task Gifts credita uma vez o valor da faixa e o Zapp avisa. Depois a mesma mensagem é reenviada de propósito e nada muda. Efeito: o ponto chega certo e nunca em dobro.

- **De (Task Gifts):** nenhuma
- **Para:** cada sistema dono + Task Gifts (extrato) + Zapp (aviso)
- **Como:** Segue o roteiro, força o reenvio pela outbox do sistema dono e compara o extrato com o valor esperado.
- **Regra de negócio:** Uma conclusão = um crédito pela chave tarefa:{id}:v{versao}.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos, Zapp Web V2
- **Depende de:** 287 (RT-13-15), 285 (RT-13-13)
- **Pronto quando:** Em todos os sistemas: 1 crédito igual ao valor esperado; o reenvio não cria segunda linha; 1 aviso no Zapp com o mesmo valor.

### 290. Ensaiar a tarefa atrasada e provar o débito diário em horas úteis  `RT-13-18`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Uma tarefa atribuída vence e fica aberta por dois dias úteis e um fim de semana. A varredura publica um tarefa.atrasada por dia útil, e o Task Gifts debita uma vez por dia. Rodar a varredura de novo no mesmo dia não duplica. Efeito: o atraso custa o combinado, nem mais nem menos.

- **De (Task Gifts):** nenhuma
- **Para:** cada sistema dono (tarefas_varrer_atrasos, pg_cron 08:15) + Task Gifts (extrato)
- **Como:** Quem criou a tarefa (ou o chefe do responsável) ajusta o prazo para o passado. São os dois únicos autorizados pela trava 0.15.1 (tarefas_pode_mudar_prazo, sql/promo_tarefas_modelo.sql:107 e :498-504). Depois roda a varredura duas vezes no mesmo dia e confere o extrato. Na conclusão, confere que atraso_horas_uteis veio do dono e não foi recalculado.
- **Regra de negócio:** Débito por dia útil de atraso com chave tarefa:{id}:atraso:{dia}; fim de semana e feriado não geram débito; tarefa própria nunca é debitada.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos
- **Depende de:** 287 (RT-13-15), 166 (C-03)
- **Pronto quando:** Em todos os sistemas: 2 débitos para 2 dias úteis, 0 no fim de semana, nenhum duplicado na segunda varredura; o atraso no extrato é igual ao atraso_horas_uteis do evento.

### 291. Ensaiar a tarefa cancelada e a reaberta e provar o estorno  `RT-13-19`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Uma tarefa concluída e pontuada é cancelada (ou reaberta). O Task Gifts estorna o crédito, e a nova conclusão gera crédito novo. Com eventos fora de ordem, vale o de maior versao_dono. Efeito: ninguém fica com ponto de tarefa desfeita, e ninguém perde ponto por erro de ordem de entrega.

- **De (Task Gifts):** nenhuma
- **Para:** cada sistema dono + Task Gifts (extrato)
- **Como:** Faz a troca direta done para cancelled (que publica reaberta e cancelada na mesma transação), depois reabre e conclui. Entrega os eventos fora de ordem e confere o saldo final.
- **Regra de negócio:** Cancelada não pontua; reaberta estorna o final anterior; vale o maior versao_dono.
- **Sistemas beneficiados:** Task Gifts V2, todos os sistemas donos
- **Depende de:** 287 (RT-13-15), 165 (C-02)
- **Pronto quando:** Em todos os sistemas: o saldo final da tarefa bate com o esperado (crédito, estorno, crédito novo) mesmo com os eventos entregues fora de ordem.

### 292. Comparar os textos de prêmio por tarefa com o que de fato acontece  `RT-13-20`

**Tipo:** portar_ui · **Reaproveitamento:** adaptar · **Estado:** a fazer

Com os ensaios feitos, confere tela por tela se a promessa 'conclua tarefas para ganhar ou atacar' virou verdade. Texto verdadeiro fica. Texto falso é corrigido ou perde a menção a tarefa. A raspadinha, por exemplo, não tem gatilho por tarefa. Efeito: o colaborador não desconfia do sistema por promessas que não se cumprem.

- **De (Task Gifts):** src/components/cards/PackList.tsx:10,46; src/pages/ScratchCardPage.tsx:24,80,104; src/pages/BossBattlePage.tsx:57,254; src/components/boss/BossDamageSourcesCard.tsx:10-16; src/components/war/WarLiveFeed.tsx:71; src/pages/DepartmentWarPage.tsx:432; src/pages/BingoPage.tsx:140; src/services/scratchCardService.ts:6; src/services/tradingCardsService.ts:6
- **Para:** Task Gifts V2 front (mesmos arquivos)
- **Como:** Faz uma tabela tela × texto × 'aconteceu no ensaio?'. Para cada 'não', abre uma PR de texto ou tira a origem 'task' do tipo, se nenhum gatilho a usa. Os gatilhos em si são do RT-10.
- **Regra de negócio:** Tela só promete prêmio que um gatilho de verdade entrega.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-10, 289 (RT-13-17), 290 (RT-13-18), 291 (RT-13-19)
- **Pronto quando:** Toda frase da lista tem a marca 'verdadeira' (ensaio prova) ou foi trocada; a raspadinha não promete carta por tarefa se não houver gatilho.
- **Itens do inventário:** I219, I313

### 293. Conferir que todos os leitores de task_scores já leem o espelho novo  `RT-13-21`

**Tipo:** verificar · **Reaproveitamento:** adaptar · **Estado:** a fazer

Antes de apagar a tabela antiga, prova que nada mais depende dela: painel de alto potencial, ranking em cache, bingo, os três gatilhos (guerra, cartas, chefão) e a lista de penalidades recentes da tela admin. Efeito: desligar o legado não quebra nenhuma tela.

- **De (Task Gifts):** src/services/highPotentialService.ts:177-182; supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:57-60; 20260806232000_bingo_rpcs_only.sql:19-27; 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-29 (guerra e cartas); 20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:101-102 (chefão); src/components/admin/PenaltyRulesManager.tsx:22 (useTaskPenalties)
- **Para:** Task Gifts camada de pontos (espelho e extrato) — trocas feitas no RT-10 e no RT-04
- **Como:** Busca task_scores e task_penalties em src/ e nas funções e gatilhos vivos (pg_proc, pg_trigger, pg_views). Cada ocorrência precisa ter sido trocada pelo espelho ou pelo extrato.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-10, bloco RT-04
- **Pronto quando:** Uma busca em pg_proc.prosrc (ILIKE '%task_scores%' e '%task_penalties%') não acha nenhuma função viva fora as que a RT-13-27 apaga. pg_depend não mostra objeto, inclusive a materialized view leaderboard_cache, que dependa das duas tabelas. pg_trigger mostra só os gatilhos que a RT-13-26 apaga. Um grep em src/ acha só os arquivos da RT-13-24 e o src/integrations/supabase/types.ts, que é regenerado na RT-13-27.
- **Itens do inventário:** I6, I242

### 294. Confirmar que não há dado de tarefa a migrar e fotografar os saldos  `RT-13-22`

**Tipo:** migrar_dado · **Reaproveitamento:** descartar · **Estado:** parcial

Na véspera do desligamento, conta de novo as 12 tabelas de tarefa e confirma que continuam vazias. Também guarda o saldo de XP e moedas de cada perfil (cerca de 8). Efeito: prova de que ninguém perde ponto e de que não há tarefa para salvar.

- **De (Task Gifts):** RELATORIO-BANCO-TASK-GIFTS-COMPLETO.md (relatório de banco de produção, não versionado):47,57-58; RELATORIO-BANCO-TASK-GIFTS.md (relatório de banco de produção, não versionado):147-167
- **Para:** Task Gifts V2 produção (consulta só de leitura) + anexo no doc Task_Gifts_V2.md
- **Como:** Faz um SELECT count(*) em task_scores, task_penalties, penalty_rules, positions, user_positions, position_task_templates, external_tasks, custom_quests, quest_steps, quest_assignments, department_missions e user_mission_progress. Exporta profiles(id, xp, coins) e economy_grants para um arquivo com data. As 8 linhas de sla_targets são metas de SRE e ficam de fora.
- **Regra de negócio:** Desligar o legado não pode mudar o saldo de ninguém.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 293 (RT-13-21)
- **Pronto quando:** A contagem dá 0 em task_scores e task_penalties (ou cada linha encontrada está migrada para o extrato com a mesma chave); a foto dos saldos está anexada com data e hora.
- **Itens do inventário:** I375

### 295. Escrever e testar a rota de volta do desligamento  `RT-13-23`

**Tipo:** documentar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Antes de apagar, deixa pronta e testada a receita para recriar o enum, as tabelas e as funções antigas se algo der errado, e escreve quando usá-la. Efeito: o dono autoriza o desligamento sabendo que dá para desfazer.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:3,49-110,155-160 (criação original de enum, tabelas e gatilhos)
- **Para:** Task Gifts V2: supabase/rollback/<data>_volta_legado_tarefa.sql (não aplicada) + seção 'Rota de volta' em ECOSSISTEMA/sistemas/Task_Gifts_V2.md
- **Como:** Gera pg_dump --schema-only dos objetos de tarefa e escreve o SQL reverso. Testa num branch de banco: aplica o desligamento, aplica a volta e confere que o schema fica igual ao de antes.
- **Regra de negócio:** Toda ação destrutiva tem volta documentada e testada antes de rodar.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 294 (RT-13-22)
- **Pronto quando:** O arquivo de volta existe; no branch de teste, desligar e voltar deixa o schema idêntico (diff vazio); a seção 'Rota de volta' diz quem aciona e em que caso.

### 296. Desligar a parte de tarefa do positionsService e os tipos copiados no front  `RT-13-24`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Apaga o código de tarefa que ninguém chama (criar ficha, concluir tarefa, aplicar penalidade, Bitrix) e o aviso morto de '+X XP'. Mantém o cadastro de cargos, modelos e regras que as telas admin usam. Efeito: some o código enganoso, que parecia dar ponto mas não dava.

- **De (Task Gifts):** src/services/positionsService.ts:56-91 (TaskScore, TaskPenalty), :281-380 (getTaskScores, getMyTaskScores, createTaskScore, completeTaskScore, getTaskPenalties, applyPenalty), :428-498 (getUserTaskStats, createBitrixTaskScore, getBitrixTaskScore); src/hooks/usePositions.ts:161-192 (useTaskScores, useMyTaskScores, useCompleteTaskScore com o aviso '+X XP') e :268-273 (useUserTaskStats); src/lib/cardPackTriggers.ts:68-74; src/lib/bossAutoHooks.ts:122-127; src/test/positionsService.test.ts; src/test/cardPackTriggers.simulation.test.ts:14-18; src/test/bossAutoHooks.simulation.test.ts:11,91,164
- **Para:** Task Gifts V2 front (remoção) e testes em src/test/
- **Como:** Remove as funções, os hooks e os tipos citados e troca useTaskPenalties em PenaltyRulesManager.tsx:20 pela leitura do extrato (RT-04). Em cardPackTriggers.ts e bossAutoHooks.ts, troca TaskCompletionStatus pelo tipo de evento que o RT-10 adotou (tarefa.concluida/atrasada/reaberta) e ajusta os dois testes de simulação. Apaga os casos de task_scores de positionsService.test.ts. Roda typecheck e a suíte do Task Gifts.
- **Regra de negócio:** Só o servidor lança pontos, a partir do evento; o front nunca conclui tarefa nem aplica penalidade.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 293 (RT-13-21), 295 (RT-13-23), bloco RT-01, bloco RT-10
- **Pronto quando:** grep por createTaskScore|completeTaskScore|applyPenalty|createBitrixTaskScore|TaskCompletionStatus|useCompleteTaskScore|getUserTaskStats em src/ (fora src/integrations/supabase/types.ts) dá 0; typecheck e testes verdes, inclusive as duas simulações de gatilho; a tela de regras de penalidade abre normalmente.
- **Itens do inventário:** I273, I93, I180

### 297. Fechar as permissões abertas de gestor em task_scores e task_penalties  `RT-13-25`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Remove as permissões que deixam qualquer gestor ou admin inserir, alterar e apagar fichas de tarefa e penalidades direto pela API, inclusive marcar 'no prazo' e disparar cartas e dano no chefão sem pontos calculados. Primeiro fecha a brecha, e o apagamento vem depois. Efeito: ninguém fabrica prêmio enquanto o legado ainda existe.

- **De (Task Gifts):** supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1276-1283; histórico em 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:141-144, 20260305235622_0cd1aee9-5c55-4d8e-8bee-14bd598cb2d2.sql:1-10 e 20260306000302_813b5413-999e-4aa0-b775-d8bfb6ac9340.sql:1-13
- **Para:** Task Gifts V2: nova migration supabase/migrations/<data>_fecha_rls_legado_tarefa.sql
- **Como:** DROP POLICY "Admins can manage penalties", "Admins can manage task scores", "Managers insert task scores" e "Managers update task scores". Depois REVOKE INSERT, UPDATE, DELETE ON task_scores, task_penalties FROM authenticated. Fica só a leitura até a RT-13-27. Pode rodar já, sem esperar a distribuição, porque hoje ninguém grava nessas tabelas pelo app.
- **Regra de negócio:** Na camada de pontos só o servidor escreve; gestor nunca edita ponto direto.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** bloco RT-01
- **Pronto quando:** pg_policies não mostra política de INSERT, UPDATE, DELETE ou ALL em task_scores e task_penalties; um insert como gestor pela API é recusado.
- **Itens do inventário:** I7, I264

### 298. Apagar os gatilhos de prêmio e de data ligados a task_scores e as funções que ficariam órfãs  `RT-13-26`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Antes de apagar a tabela antiga, tira os três gatilhos que davam prêmio quando uma linha de task_scores mudava (dano no chefão, pacote de cartas, pontos na guerra) e as funções deles, além do gatilho de data de alteração. Os índices saem junto com a tabela. Efeito: nenhum prêmio pode mais nascer da ficha antiga e o banco não fica com função solta que ninguém chama.

- **De (Task Gifts):** supabase/migrations/20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-29 (trg_war_hook_task_scores, trg_card_pack_task_scores); 20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82,101-104 (boss_hook_task_scores, trg_boss_damage_task_scores); 20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:73 (war_hook_task_scores); 20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:37 (card_pack_hook_task_scores); 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:158 (update_task_scores_updated_at); 20261228230000_reaproveita_indices_de_producao.sql:152-156
- **Para:** Task Gifts V2: migration <data>_desliga_legado_tarefa.sql (a mesma da RT-13-27, antes dos DROP TABLE)
- **Como:** Só depois que o RT-10 ligou os gatilhos novos ao espelho de pontos: DROP TRIGGER trg_war_hook_task_scores, trg_card_pack_task_scores, trg_boss_damage_task_scores e update_task_scores_updated_at ON task_scores. Em seguida DROP FUNCTION war_hook_task_scores(), card_pack_hook_task_scores() e boss_hook_task_scores(). O gatilho de external_tasks fica para quando essa tabela for desligada (RT-01), e os de positions, position_task_templates e penalty_rules ficam enquanto essas tabelas existirem.
- **Regra de negócio:** Prêmio por tarefa só nasce do evento de tarefa lido pela camada de pontos, nunca de uma linha de tabela editada.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 297 (RT-13-25), bloco RT-10
- **Pronto quando:** pg_trigger não mostra nenhum gatilho em task_scores. to_regprocedure('public.war_hook_task_scores()'), to_regprocedure('public.card_pack_hook_task_scores()') e to_regprocedure('public.boss_hook_task_scores()') retornam nulo. Depois da RT-13-27, pg_indexes não tem nenhum idx_task_scores_* nem idx_task_penalties_task_score_id.
- **Itens do inventário:** I22, I266

### 299. Apagar task_scores, as penalidades antigas, as funções e o enum próprio  `RT-13-27`

**Tipo:** descartar · **Reaproveitamento:** descartar · **Estado:** a fazer

Apaga o segundo cadastro de tarefa do Task Gifts: as tabelas task_scores e task_penalties, as funções que concluíam tarefa e aplicavam penalidade e o enum task_completion_status. A tabela de regras de penalidade só sai se o RT-04 a tiver substituído pela tabela de faixas. Efeito: o Task Gifts fica só com pontos, como manda a DD-88.

- **De (Task Gifts):** supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:3 (enum), :49-81 (task_scores), :84-95 (task_penalties), :162-201 (apply_task_penalty), :202+ (complete_task_score); 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:224-307; 20260522143342_97cca971-5225-43e6-9969-c31483764926.sql:17,31
- **Para:** Task Gifts V2: migration <data>_desliga_legado_tarefa.sql + src/integrations/supabase/types.ts regenerado
- **Como:** DROP FUNCTION complete_task_score(uuid, task_completion_status) e apply_task_penalty(uuid, uuid, text, integer, integer, text, uuid), com as assinaturas de 20260522143342:17,31. Depois DROP TABLE task_penalties e task_scores (os índices idx_task_scores_* e idx_task_penalties_task_score_id saem junto) e DROP TYPE task_completion_status. Regenera os tipos do Supabase e confere que o build passa.
- **Regra de negócio:** O Task Gifts não guarda tarefa nem situação de tarefa: guarda só o lançamento de pontos ligado à chave do evento.
- **Sistemas beneficiados:** Task Gifts V2
- **Depende de:** 296 (RT-13-24), 298 (RT-13-26)
- **Pronto quando:** to_regclass('public.task_scores') e to_regclass('public.task_penalties') retornam nulo; to_regtype('public.task_completion_status') retorna nulo; types.ts não tem task_scores nem task_completion_status; o build e os testes passam.
- **Itens do inventário:** I1, I6, I242, I243

### 300. Verificar depois do desligamento que nenhum ponto se perdeu e fechar a documentação  `RT-13-28`

**Tipo:** verificar · **Reaproveitamento:** novo (não existe no Task Gifts) · **Estado:** a fazer

Repete em produção o ensaio da tarefa atribuída (RT-13-17) num sistema e compara o saldo de cada perfil com a foto da véspera. Atualiza a ficha do Task Gifts: 'só pontua', sem task_scores, com a rota de volta. Efeito: o dono recebe a prova de que o legado saiu sem perder ponto de ninguém.

- **De (Task Gifts):** nenhuma (compara com a foto de saldos da RT-13-22)
- **Para:** Task Gifts V2 produção + doc do ecossistema (sistemas/Task_Gifts_V2.md, cartões RB-190 e RB-207)
- **Como:** Compara profiles(xp, coins) e economy_grants com a foto, aceitando só os lançamentos do ensaio, e roda o check-promo-tarefas --kit em todos os sistemas mais uma vez. Marca RB-190 e RB-207 como entregues no doc.
- **Regra de negócio:** Desligar o legado não pode mudar o saldo de ninguém.
- **Sistemas beneficiados:** Task Gifts V2, Zapp Web V2, todos os sistemas donos
- **Depende de:** 299 (RT-13-27), 286 (RT-13-14), 292 (RT-13-20)
- **Pronto quando:** Os saldos de todos os perfis são iguais à foto, menos os lançamentos do ensaio; o ensaio pós-desligamento credita 1 vez; o check --kit passa em todos os sistemas; Task_Gifts_V2.md não cita task_scores como vivo.


---

## Revisão de completude

- 9 (RT-00-09): entrou "O plano não leva para o motor os modelos de PDI (pdi_templates, com ações e cargo-alvo) nem o gerador de PDI pelo 9-box, que cria ações com prazos escalonados. As RT-07-04 e RT-07-10 só convertem os três geradores de plano de ação." no lugar de etapa duplicada
- 175 (RT-08-13): entrou "Nenhuma etapa trata as telas onde o PDI cria, data e conclui ações (PlanDetailView, DevelopmentPlanManager, modelos em Pdi.tsx). A RT-07-06 só cobre o serviço, e depois da troca essas telas continuariam gravando nas tabelas congeladas." no lugar de etapa duplicada
- 261 (RT-12-13): entrou "O relatório executivo mensal e o aviso aos administradores contam as ações de postmortem (total, concluídas, atrasadas) lendo postmortem_actions. Quando essas ações virarem tarefas (RT-07-11/RT-07-16), o indicador 'Ações atrasadas' passa a mostrar zero sem que ninguém perceba." no lugar de etapa duplicada
- 75 (RT-03-19): entrou "Ninguém troca a fonte dos leitores de conclusão de ação de PDI e de feedback 360: o índice de alto potencial (progresso do PDI e feedbacks enviados) e os selos de comportamento por ações de PDI (3, 10 e 25). Quando as ações virarem tarefas, esses números param de crescer." no lugar de etapa duplicada
- 260 (RT-12-12): entrou "O desafio semanal 'Complete 1 ação do seu PDI' (70 XP) é sorteado para as pessoas mas nunca avança, porque nada chama advance_challenge. E advance_challenge aceita, de qualquer pessoa logada, qualquer tipo com qualquer incremento: é a mesma falha de avanço livre que a RT-02-17 fecha nas missões." no lugar de etapa duplicada
- 268 (RT-12-20): entrou "O teste da regra de pacote (RT-07-05) não aproveita os casos já escritos no Task Gifts: prazo legal do plano NR-1 por nível de risco (30/60/90 dias, menor conforme o risco cresce) e plano do 9-box (posição inválida não grava nada, falha no meio não deixa ação solta)." no lugar de etapa duplicada
- 275 (RT-13-03): entrou "Existe uma segunda estrutura de 'quem avalia quem' no 360 (feedback_evaluations: avaliador, avaliado, pendente, lembrete enviado) que nenhum código usa. O plano leva só feedback_requests (RT-07-13) e não diz o que fazer com ela, o que deixa margem para alguém migrar a tabela errada." no lugar de etapa duplicada
- 7 (RT-00-07): entrou "Metas/OKR (goals, key_results, goal_updates, goal_templates) têm prazo, prioridade, XP e alerta de 'OKR em risco' no copiloto do gestor. O plano não diz se meta é tarefa, e o dono vai perguntar." no lugar de etapa duplicada
- 82 (RT-03-26): entrou "As cinco estruturas que viram tarefa têm testes próprios que vão quebrar ou passar a mentir quando as tabelas congelarem. Nenhuma etapa diz o que portar e o que apagar." no lugar de etapa duplicada
- 207 (RT-10-09): entrou "O feed social, a linha do tempo do perfil, a comparação semanal e o painel em tempo real só mostram 'quest_completed' (que a trilha também grava). Nenhuma etapa decide se a tarefa concluída com pontos aparece para os colegas, e com que detalhe, já que o título da tarefa pode ser confidencial." no lugar de etapa duplicada
- 218 (RT-10-20): entrou "Nenhuma etapa impede o débito diário de atraso de cair em quem está de férias, afastado ou já desligado. O Task Gifts só tem expediente por departamento (attendance_settings) e não sabe de ausências; a fonte certa de calendário é o DP V3 (DD-89)." no lugar de etapa duplicada
- 10 (RT-00-10): entrou "Ninguém decidiu quem ganha e quem perde ponto quando a tarefa tem coexecutores (a RT-08-17 os coloca na tela) ou quando o responsável muda no meio do prazo ou do atraso. task_scores tinha um dono só." no lugar de etapa duplicada
- 76 (RT-03-20): entrou "Falta a etapa que aplica no consumidor a decisão de coexecutor e de troca de responsável, e que leva ao evento os dados de que ela precisa." no lugar de etapa duplicada
- 164 (RT-08-02): entrou "A liga semanal fecha toda segunda (sobe e desce quem está na ponta e zera o XP da semana). Nenhuma etapa diz o que acontece quando uma tarefa é reaberta ou cancelada depois que a semana do crédito já fechou: reabrir a liga, descontar na semana atual ou ignorar." no lugar de etapa duplicada
- 166 (RT-08-04): entrou "Há cerca de 8 perfis no Task Gifts, mas tarefas serão concluídas por todos os colaboradores do DP. Nenhuma etapa diz o que acontece com o crédito de quem ainda não tem perfil: some, quebra a fila ou espera." no lugar de etapa duplicada
- 196 (RT-09-08): entrou "Nenhuma etapa decide o que acontece com o débito já lançado quando o chefe prorroga o prazo de uma tarefa que já estava atrasada. Sem regra, prorrogar vira o jeito de apagar penalidade, ou a prorrogação legítima não alivia nada." no lugar de etapa duplicada
- 172 (RT-08-10): entrou "Falta a etapa que aplica no lançamento diário a decisão sobre prorrogação depois do atraso." no lugar de etapa duplicada
- 116 (RT-05-12): entrou "O roteiro de ensaio (RT-13-15 a RT-13-19) não cobre os casos novos: férias, coexecutor, troca de responsável, prorrogação, estorno depois do fechamento da liga e crédito de quem não tem perfil." no lugar de etapa duplicada
- 270 (RT-12-22): entrou "A RT-08-08 só remove Quests.stories. Outras sete histórias do Storybook simulam tarefa ('Tarefa concluída! +50 XP', 'Completar 3 tarefas', 'Status das Tarefas'), o que contradiz a RT-08-26 ('o Task Gifts não tem tela de tarefa') e ensina o padrão errado." no lugar de etapa duplicada
- 267 (RT-12-19): entrou "O módulo de trilha do tipo checklist ('Complete todas as tarefas para avançar') é o único lugar fora das missões onde o Task Gifts chama algo de tarefa. O plano não registra que ele fica como conteúdo de treinamento e não vira tarefa." no lugar de etapa duplicada
- 11 (RT-00-11): entrou "O registro de 'nada a migrar e nenhum job de tarefa' está errado: check-overdue-postmortems varre ações de incidente vencidas, exec-monthly-report-generation conta ações atrasadas e refresh-leaderboard-cache soma tasks_completed de task_scores. Quem confiar no registro desliga uma coisa e quebra outra." no lugar de etapa duplicada
- 81 (RT-03-25): entrou "A RT-01-17 apaga webhook_idempotency, mas não desliga o job cleanup-idempotency-keys (a cada 2 horas) nem apaga a função cleanup_expired_idempotency_keys. O job passa a falhar 12 vezes por dia e dispara o vigia dos jobs." no lugar de etapa duplicada

Conferi o repositório /home/user/adm01-debug/task_gifts_v2 (main e570b96) procurando tarefa, prazo, checklist, lembrete, vencido e o uso das tabelas das cinco estruturas. O inventário não tinha item sem etapa. As 22 trocas acima vêm de lacunas novas, marcadas NOVO-01 a NOVO-22 em itens_inventario, para entrar no inventário com id I<n> definitivo.

O que saiu são etapas duplicadas, com mesma origem e mesmo efeito: RT-00-07, RT-00-09, RT-00-10, RT-00-11 (trocada pela versão corrigida RT-00-15), RT-03-19, RT-03-20, RT-03-25, RT-03-26, RT-05-12, RT-08-02, RT-08-04, RT-08-10, RT-08-13, RT-09-08, RT-10-09, RT-10-20, RT-12-12, RT-12-13, RT-12-19, RT-12-20, RT-12-22 e RT-13-03.

Dependências a redirecionar no plano: RT-00-09 -> RT-07-01; RT-00-07 -> RT-03-01/RT-04-01; RT-03-19 -> RT-11-16; RT-03-20 -> RT-11-17; RT-08-02/RT-08-04 -> RT-13-24 e RT-04-03; RT-08-10 -> RT-06-17; RT-08-13 -> RT-06-18; RT-09-08 -> RT-10-26; RT-10-09 -> RT-02-16; RT-10-20 -> RT-03-18; RT-12-12 -> RT-04-18; RT-12-13 -> RT-02-18; RT-12-19/RT-12-20 -> RT-06-20; RT-12-22 -> RT-08-21; RT-13-03 -> RT-02-02; RT-03-25 -> RT-12-10; RT-03-26 -> RT-12-18; RT-05-12 -> RT-03-04/RT-04-08; RT-00-11 -> RT-00-15.

Ainda fica de fora, por valor menor ou por estar fora do escopo:
1. action_plan_updates (histórico de status e comentários do plano 5W2H, 20251225223108:243-252). É do plano, não do item. Basta citar na RT-07-14 se houver linhas.
2. Os alertas 'PDI atrasado' do AICopilotDashboard.tsx:78-85 e do ManagerConsolidatedDashboard.tsx:40-116,257-292. Usam o prazo do plano, não da ação, e ficam no sistema dono do PDI.
3. pdi_mentors como possível observador da tarefa acao_pdi.
4. Desafios semanais de outros tipos e missões de mentoria. Não dependem de tarefa (a RT-11-22 já registra).
5. O texto da RT-01-17 deveria citar também a linha 26 da migration 20260520163657, que a RT-01-23 trata.

Outras duplicações que sobraram, para uma próxima rodada se precisar abrir espaço:
- RT-02-06 com RT-06-06 (motivo da devolução no evento);
- RT-04-19 com RT-13-25 e RT-13-27 (permissões e DROP de task_penalties);
- RT-10-23/RT-10-24/RT-10-25 com RT-11-16 (churn, trilhas e coach);
- RT-08-03 com RT-13-24 (tipos do front).

Nada disso veio da memória do usuário: a memória deste repositório está vazia e não foi usada.


---

## Anexo — inventário conferido (375 itens)

| Id | Área | Tipo | Item | Onde | Situação | Decisão | Destino | Já existe no promo-tarefas |
|---|---|---|---|---|---|---|---|---|
| I1 | banco | tabela | Enum task_completion_status (pending, on_time, late, rejected, rework) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:3 (nunca redefinido); search_path das funções que o usam em 20260522143342_97cca971-5225-43e6-9969-c31483764926.sql:11-31 | parcial | descartar | nenhum (o promo-tarefas já tem a lista dele) | sql/promo_tarefas_modelo.sql:368-369 (check de status backlog/todo/doing/waiting/done/cancelled) |
| I2 | banco | tabela | Tabela positions (cargos) | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:6-15; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1171-1172; índice 20261228230000_reaproveita_indices_de_producao.sql:121; trigger updated_at 20251223002456:156 | usado | descartar | nenhum: cargo vem do DP V3 | sql/promo_tarefas_modelo.sql:24-44 (acesso_usuario com departamento_id e chefe_id) |
| I3 | banco | tabela | Tabela position_task_templates (rotina de tarefas por cargo) | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1169-1170 (gestor de qualquer área edita qualquer modelo); índice 20261228230000:120; trigger 20251223002456:157 | usado | so_ideia | promo-tarefas motor SQL (regra por agenda + recorrência) e Task Gifts camada de pontos (peso por tipo e cargo) | sql/promo_tarefas_modelo.sql:317-349 (regras_tarefa: titulo_modelo, checklist_modelo, sla_horas_uteis, prioridade; só por evento, sem agenda); src/hooks/tasks/recorrencia.ts:42-92 (recorrência só em função pura, sem gerador no banco) |
| I4 | banco | tabela | Tabela user_positions (pessoa x cargo) | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:38-47; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1341-1343; índice 20261228230000:174 | usado | descartar | nenhum: vínculo vem do DP V3 | sql/promo_tarefas_modelo.sql:24-44 (acesso_usuario) |
| I5 | banco | funcao_sql | Função get_user_department_id | última versão 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:735-749 (criada em 20260727230544_2dc28ece-3091-4d64-900d-c9af22c8ba3f.sql:10-24); chamada também pelo front em src/hooks/useWarLeadership.ts:24 | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:24-44 (acesso_usuario.departamento_id) |
| I6 | banco | tabela | Tabela task_scores (a tarefa pontuada) | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-81; RLS 20251223002456:141-144 (INSERT/UPDATE abertos com true) -> 20260305235622_0cd1aee9-5c55-4d8e-8bee-14bd598cb2d2.sql:1-10 -> 20260306000302_813b5413-999e-4aa0-b775-d8bfb6ac9340.sql:1-13 -> final 20261228140000_congela_rls_e_grants_producao.sql:1279-1283; índices 20261228230000_reaproveita_indices_de_producao.sql:153-156; trigger updated_at 20251223002456:158 | parcial | adaptar | Task Gifts camada de pontos (espelho local do fato recebido, não tarefa) | sql/promo_tarefas_modelo.sql:356-404 (tarefas); contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis, origem, tipo) |
| I7 | banco | rls | RLS de task_scores: gestor de qualquer área cria e altera qualquer tarefa | 20261228140000_congela_rls_e_grants_producao.sql:1279 (FOR ALL admin ou gestor), :1281 (INSERT), :1282 (UPDATE), :1283 (SELECT próprio ou gestor) | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:65-101 (tarefas_pode), :1141-1166 (grants por coluna e policies de tarefas) |
| I8 | banco | tabela | Tabela task_penalties (histórico de descontos) | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:84-94; CHECK de não negativo 20261256000000_fecha_forjas_criticas_da_economia.sql:16-27; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1276-1278; índice 20261228230000:152 | usado | so_ideia | Task Gifts camada de pontos (linha de débito no extrato) | sql/promo_tarefas_modelo.sql:717-796 (tarefas_varrer_atrasos publica tarefa.atrasada); contratos/eventos/tarefa.atrasada/v1.json |
| I9 | banco | tabela | Tabela penalty_rules + carga das 6 faixas | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:97-117 (tabela), :320-326 (carga), :159 (trigger); RLS final 20261228140000_congela_rls_e_grants_producao.sql:1161-1162; tela src/pages/AdminPanel.tsx:265 | parcial | adaptar | Task Gifts camada de pontos (tabela de faixas de bônus e penalidade) | contratos/eventos/tarefa.atrasada/v1.json (dias_uteis_atraso, atraso_horas_uteis); nada equivalente para retrabalho |
| I10 | banco | funcao_sql | Função apply_task_penalty | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:162-199 (corpo nunca redefinido); grants 20260711192623_7a46baef-8f78-4c1d-a09f-c03ede842682.sql:28,52; 20260711194518_21fe4b98-2203-4c4c-9e6e-473619271142.sql:10 (revoga); 20261226120000_revoga_execute_anon_security_definer.sql:51,132-134 (reabriu); 20261256000000_fecha_forjas_criticas_da_economia.sql:10-13 (só service_role, conferido em produção) | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:717-796 e :800-811 (varredura diária de atraso e agenda pg_cron) |
| I11 | banco | funcao_sql | Função complete_task_score (conclusão e cálculo de pontos) | última versão 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-348 (antes: 20251223002456:202-317 e 20260728183016_7700507e-bccb-4244-9fa4-6c9e79440974.sql:2-133); EXECUTE para authenticated por 20261226120000_revoga_execute_anon_security_definer.sql:56,132-134 | morto | adaptar | Task Gifts camada de pontos (consumidor de tarefa.concluida) | sql/promo_tarefas_modelo.sql:563-632 (tarefas_publicar_ponte: publica tarefa.concluida v2 com atraso medido) |
| I12 | banco | regra_de_negocio | Regra: valor por conclusão (no prazo cheio, atrasada com desconto, padrão 50 XP/25 moedas) | 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-305 | morto | adaptar | Task Gifts camada de pontos (etapas 165, 168, 169 do plano) | contratos/eventos/tarefa.concluida/v2.json (origem e atraso_horas_uteis; quem pontua decide o valor); sql/promo_tarefas_modelo.sql:550-561 (tarefas_origem: regra/propria/atribuida) |
| I13 | banco | regra_de_negocio | Regra antifraude: 'declarou no prazo depois do prazo' vira atrasada | 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:267-271 (atraso calculado em :262-265) | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:107-127 (tarefas_pode_mudar_prazo) e :563-632 (atraso medido contra p_prazo_anterior) |
| I14 | banco | regra_de_negocio | Regra de revisão pelo gestor: devolver para retrabalho ou rejeitar, com desconto | 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256 (só gestor rejeita/devolve; colaborador só conclui se pendente, :252-254), :285-292 (retrabalho tira o desconto de retrabalho; rejeitada perde todo o XP), :316 (conta retrabalhos) | morto | so_ideia | promo-tarefas motor SQL (aceite do criador ao concluir, com devolução que reabre) + contrato de evento (motivo da devolução) | nenhum para aceite; contratos/eventos/tarefa.reaberta/v1.json cobre só reabrir (status_anterior, sem motivo) |
| I15 | banco | funcao_sql | Função process_external_task (tarefa de fora vira task_score) | 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:175-227; grants 20260711192623_7a46baef-8f78-4c1d-a09f-c03ede842682.sql:26,50 (só service_role) | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:894-1017 (tarefas_processar_evento) + edge/tarefas-inbox |
| I16 | banco | funcao_sql | Função complete_external_task | 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:230-327; grants 20260711192623:27,51 (só service_role) | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:563-632 (ponte tarefa.concluida/cancelada/reaberta) |
| I17 | banco | tabela | Tabela external_tasks | 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:67-90; RLS 20260306000250_9e08c853-f542-4a34-95f3-606b6857f06e.sql:1-6 -> final 20261228140000_congela_rls_e_grants_producao.sql:955-956; índices 20261228230000:70-71; trigger 20251223004907:137-139 | morto | so_ideia | Task Gifts camada de pontos (chave única do espelho do fato) | sql/promo_tarefas_modelo.sql:471-479 (tarefa_inbox, chave evento_id) e chave tarefa:{id}:v{versao} da ponte (:563-632) |
| I18 | banco | tabela | Tabela external_api_keys (chaves de API para sistemas que mandavam tarefas) | 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:2-16; segredo com hash 20260728205541_a9eda956-7c86-4797-a55a-f6b543975fc2.sql:1-19; nulabilidade 20261228160000_habilita_criacao_de_chave_de_api.sql:31 e 20261228220000_alinha_nulabilidade_external_api_keys.sql:17-18; RLS final 20261228140000:954; trigger 20251223004907:129-131 | parcial | descartar | nenhum | sql/promo_eventos_modelo.sql:27-48 (evento_destinos) e edge/eventos-inbox |
| I19 | banco | funcao_sql | Funções de chave de API: validate_api_key, create/rotate/set_active/delete/list_external_api_key(s) | validate_api_key última 20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:1896-1928; create 20260728210216_01d79f58-57ea-48d9-a859-ef3ddf891190.sql:2; rotate :46; set_active :79; delete :111; list última 20261228170000:909-936 | parcial | descartar | nenhum (limpeza RB-207) | edge/_shared/promo-tarefas (assinatura dos eventos) |
| I20 | banco | tabela | Tabela api_request_logs | 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:19-31; RLS final 20261228140000:748; grants fechados 20260728190509_9a915ba1-7b47-4b4b-b425-42cddaa69775.sql:1 | morto | descartar | nenhum | sql/promo_eventos_modelo.sql:118-135 (evento_inbox guarda cada evento recebido) |
| I21 | banco | tabela | Tabela bitrix24_sync_mappings (mapa entidade local x tarefa do Bitrix) | 20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:16-28 (bitrix_entity_type inclui 'task', :21) | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:382-388, :406-407 (ref_tipo, ref_id, chave_idempotencia) |
| I22 | banco | gatilho | Gatilhos updated_at das tabelas de tarefa | 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:156-159 (positions, position_task_templates, task_scores, penalty_rules); 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:137-139 (external_tasks) | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:484-528 e :666-670 (tarefas_antes_de_gravar, tarefas_registrar_evento) |
| I23 | banco | gatilho | Gancho war_hook_task_scores (guerra de departamentos conta tarefa concluída) | função 20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:73-96; trigger recriado em 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-26; revoga EXECUTE 20260727231946_fbeb3b4e-5033-43df-8553-8fca62c1cb66.sql:1 e 20261228190000_revoga_execute_publico_anon_funcoes.sql:55 | morto | adaptar | Task Gifts camada de pontos (guerra passa a ouvir tarefa.concluida) | contratos/eventos/tarefa.concluida/v2.json |
| I24 | banco | gatilho | Gancho card_pack_hook_task_scores (3 pacotes de cartas por tarefa no prazo) | função 20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:37-52; trigger final 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:28-29 (só em UPDATE de status, is_late, rework_count); revoga EXECUTE 20261228190000:30 | parcial | adaptar | Task Gifts camada de pontos (prêmio por tarefa.concluida com atraso 0) | contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis = 0 é no prazo) |
| I25 | banco | gatilho | Gancho boss_hook_task_scores (dano no chefão por tarefa no prazo) | 20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82-104 (trigger AFTER INSERT OR UPDATE em :101-104, nunca recriado); revoga EXECUTE 20261228190000_revoga_execute_publico_anon_funcoes.sql:26 | parcial | adaptar | Task Gifts camada de pontos | contratos/eventos/tarefa.concluida/v2.json |
| I26 | banco | funcao_sql | Função bingo_metric_value (casas do bingo que contam tarefas) | última versão 20260806232000_bingo_rpcs_only.sql:9-92 (ramos de tarefa :18-29); 1ª versão 20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:106-191; casas semeadas :434-440 (6 de 24) | parcial | adaptar | Task Gifts camada de pontos | contratos/eventos/tarefa.concluida/v2.json |
| I27 | banco | tabela | Materialized view leaderboard_cache com tasks_completed + job de refresh | 20261228120000_cron_jobs_e_leaderboard_cache.sql:29-78 (view, contagem de tarefas :57-60); cron refresh-leaderboard-cache a cada 5 min :158-162; única leitura: idade do cache no painel de saúde 20261228130000_recupera_funcoes_e_views_ausentes.sql:177 | parcial | descartar | nenhum |  |
| I28 | banco | funcao_sql | Coluna profiles.quests_completed + função increment_quests_completed | coluna 20251212191618_c4be8585-0081-43e5-b20c-b46286802027.sql:12; função 20261218000000_profiles_economia_rpcs.sql:176-197 (EXECUTE para authenticated em :199); somada também por complete_task_score (20261228170000:323) e complete_external_task (20251223004907:297) | usado | descartar | nenhum |  |
| I29 | banco | tabela | Tabela custom_quests (missões criadas pelo gestor) + enums quest_difficulty/quest_status | 20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:2,5 (enums), :8-25 (tabela), :130-133 (trigger), :136-137 (índices); RLS final 20261228140000_congela_rls_e_grants_producao.sql:875-878 | usado | so_ideia | Task Gifts camada de pontos (missão que se cumpre com tarefas concluídas) |  |
| I30 | banco | tabela | Tabela quest_steps (etapas da missão) | 20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:28-36, :138; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1213-1218 | usado | so_ideia | promo-tarefas motor SQL (opção de checklist sequencial) | sql/promo_tarefas_modelo.sql:425-435 (tarefa_checklist com obrigatorio e posicao) e :673-697 (trava de conclusão) |
| I31 | banco | tabela | Tabela quest_assignments (missão atribuída à pessoa) | 20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:39-46, :139-140; RLS final 20261228140000_congela_rls_e_grants_producao.sql:1209-1212; índice 20261228230000:136 e dedup 20261228310000_dedup_indices_redundantes.sql:99; DELETE revogado 20260728190509:1 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:356-404 (responsavel_id, criado_por_id) |
| I32 | banco | funcao_sql | Função complete_quest_assignment (conclui missão e credita) | 20261230000000_economia_valor_no_servidor.sql:372-408; ramo 'quest' de economy_reward_source na última versão 20261245010000_fatos_da_economia_no_servidor.sql:78-84; chamada em src/services/profilesService.ts:265 (via questsService.completeQuest :217 -> useCompleteQuest em src/hooks/useQuests.ts:236 -> tela src/pages/MinhasMissoes.tsx:23) | usado | so_ideia | Task Gifts camada de pontos |  |
| I33 | banco | tabela | Tabela department_missions + enum mission_frequency (missões recorrentes por métrica) | 20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:2 (enum), :5-20 (tabela), :89-91 (trigger); RLS final 20261228140000_congela_rls_e_grants_producao.sql:885-886; FK 20261030120000_onda2_fk_explicit_delete.sql | usado | so_ideia | Task Gifts camada de pontos (métrica 'tarefa concluída' alimentada pelo evento) |  |
| I34 | banco | tabela | Tabela user_mission_progress (progresso por período) | 20251213020807_83148b3d-b345-40e8-9a18-ba77584c933a.sql:23-34 (UNIQUE user, missão, início do período); escrita direta fechada 20261245010000_fatos_da_economia_no_servidor.sql:916-941 | usado | so_ideia | promo-tarefas motor SQL (chave de ocorrência da recorrência) | src/hooks/tasks/recorrencia.ts:51-66 (chaveDaOcorrencia, só função pura) |
| I35 | banco | funcao_sql | Função mission_period (período diário/semanal/mensal no fuso de São Paulo) | 20261245010000_fatos_da_economia_no_servidor.sql:553-569 | usado | so_ideia | promo-tarefas motor SQL (gerador de recorrência) | src/hooks/tasks/recorrencia.ts:42-92; sql/promo_tarefas_modelo.sql:160-169 (tarefas_eh_dia_util) |
| I36 | banco | funcao_sql | Funções ensure_mission_progress, open_mission_progress, advance_mission | 20261245010000_fatos_da_economia_no_servidor.sql:571-615, :617-630, :632-692 | usado | descartar | nenhum (ficam no Task Gifts como jogo) |  |
| I37 | banco | funcao_sql | Função claim_mission_reward | 20261232010000_missao_e_kudos_no_servidor.sql:29-66; ramo 'mission' exige conclusão 20261232010000:145-184 e versão final 20261245010000:85-92 | usado | descartar | nenhum (fica no Task Gifts) |  |
| I38 | banco | tabela | Tabela economy_grants (extrato de pontos com chave única) | 20261230000000_economia_valor_no_servidor.sql:42-63 (UNIQUE user, kind, source_id, credit em :50; CHECK amount >= 0) | parcial | adaptar | Task Gifts camada de pontos (kind 'task', débito e estorno) | nenhum por desenho (pontos não ficam no promo-tarefas) |
| I39 | banco | funcao_sql | Função economy_credit | última versão 20261232060000_combo_e_kudos_tudo_no_servidor.sql:28-144 (EXECUTE para authenticated em :144; 1ª versão 20261230000000:218-310 era só service_role) | usado | adaptar | Task Gifts camada de pontos |  |
| I40 | banco | funcao_sql | Função economy_reward_source (catálogo de valores por tipo de fato) | última versão 20261245010000_fatos_da_economia_no_servidor.sql:57-180 (antes 20261230000000:96-212 e 20261238060000:24-149) | usado | adaptar | Task Gifts camada de pontos (ramo 'task' lendo o espelho local, sem auth.uid()) | contratos/eventos/tarefa.concluida/v2.json (origem) |
| I41 | banco | design | Aprovação em dupla com histórico (desenho de referência para aprovar tarefa) | 20260727183427_72f9c05a-39cb-439b-9460-a965561e3d62.sql:10-20 (trilha purchase_approvals), :43-156 (review_purchase: 1ª aprovação, 2º aprovador diferente em :86-100) | usado | so_ideia | promo-tarefas motor SQL (tarefa de aprovação, robô de dinheiro com 2ª aprovação) | nenhum (lacuna L06) |
| I42 | banco | teste | Testes de positionsService (cargos, modelos, tarefas, penalidades) | src/test/positionsService.test.ts:45-344 | usado | descartar | nenhum | edge/testes/ponte.test.ts (ponte de eventos e régua de prazo) |
| I43 | banco | servico | Leitura de task_scores no painel de alto potencial (taxa de entrega no prazo) | src/services/highPotentialService.ts:176-182 (task_scores is_late, só on_time/late); tela src/components/manager/HighPotentialsPanel.tsx:29; teste src/test/highPotentialService.test.ts | parcial | so_ideia | Task Gifts camada de pontos (indicador 'entrega no prazo' a partir do espelho de tarefa.concluida) | contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis, origem) |
| I44 | banco | servico | Espelhos em TypeScript dos ganchos de cartas e chefão (regra 'só transição real premia') | src/lib/cardPackTriggers.ts:68-91 (task_scores -> 3 pacotes); src/lib/bossAutoHooks.ts:1-22 e :122-138 (task_scores -> dano); testes src/test/bossAutoHooks.simulation.test.ts e src/test/cardPackNotifications.simulation.test.ts | parcial | so_ideia | Task Gifts camada de pontos (testes do consumidor de tarefa.concluida) | edge/testes/idempotencia.test.ts e ponte.test.ts (lado do dono) |
| I45 | banco | teste | Espelho TS e teste da guerra que trancam o status errado 'completed' | src/lib/warAutoHooks.ts:154 (exige status 'completed'); src/test/warAutoHooks.simulation.test.ts:44-50 e :169-184 (sorteia 'completed'/'in_progress' e espera 2 pontos com 'completed') | parcial | descartar | nenhum (reescrever junto com o consumidor de tarefa.concluida) |  |
| I46 | banco | tabela | Assinatura de webhook com eventos task.completed e task.overdue | tabela webhook_subscriptions 20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:34-49 (events TEXT[]); opções na tela src/pages/WebhookSubscriptionNew.tsx:19-20 e src/components/webhooks/EditWebhookDialog.tsx:16-17; teste src/test/webhookCriacaoReplace.test.tsx:37; envio supabase/functions/webhook-dispatcher/index.ts:50 | parcial | descartar | nenhum (limpeza junto com RB-207) | contratos/eventos/tarefa.concluida, tarefa.atrasada; sql/promo_eventos_modelo.sql:50-83 (outbox) |
| I47 | banco | tabela | Ações de postmortem + varredura diária de atraso (cron) | tabela 20260712222316_d8f7eabc-3e3b-437f-b041-70b9f3b88f9b.sql:2-15 (dono, prioridade, status, prazo); carimbo de conclusão :37-54; varredura check_overdue_postmortem_actions :57-115 (alerta de segurança 1 por dia); cron 'check-overdue-postmortems' 09:00 UTC em 20261228120000_cron_jobs_e_leaderboard_cache.sql:95-99; tela src/pages/Postmortems.tsx; serviço src/services/postmortemActionsService.ts | usado | descartar | promo-tarefas no sistema dono do monitoramento (tarefa de tipo 'acao_postmortem' com prazo e varredura padrão) | sql/promo_tarefas_modelo.sql:717-796 e :800-811 (tarefas_varrer_atrasos + pg_cron) |
| I48 | banco | tabela | Itens de plano de ação 5W2H (clima, NR-1, ouvidoria) | action_plans 20251225223108_0cefeb56-0f31-454b-8422-7dad048d070f.sql:172-207 (xp_reward 200); action_plan_items :210-240 (o quê, por quê, quando início/fim, responsável, como, custo, status, prioridade, % feito); RLS final 20261228140000_congela_rls_e_grants_producao.sql:711-716; serviço src/services/actionPlansService.ts | usado | descartar | promo-tarefas (cada item vira tarefa atribuída no sistema que for dono do clima/NR-1) | sql/promo_tarefas_modelo.sql:356-404 (tarefas) e :425-435 (checklist) |
| I49 | banco | funcao_sql | Geradores de plano de ação a partir de diagnóstico (lote de tarefas com prazos escalonados) | generate_action_plan_from_factor 20260726160940_73598534-820c-416f-8663-cb0272ff160a.sql:96-196 (idempotência por fator+área :133-144; prazos escalonados :176-192); modelos engagement_action_playbooks :22; generate_action_plan_from_nr1_category 20260726161955_76f4a445-1f0f-430f-abf1-7218834a3649.sql:11-149; generate_action_plan_from_opinion 20260726183048_19ef339e-010a-4695-80e5-3e0448a5bf44.sql:8-70; chamadores src/services/actionPlanGeneratorService.ts:29, src/services/nr1RiskService.ts:141, src/services/opinionsService.ts:128 | usado | so_ideia | promo-tarefas motor SQL (regra que cria um conjunto de tarefas encadeadas com prazos relativos) | sql/promo_tarefas_modelo.sql:317-349 e :894-1017 (regras_tarefa com chave_negocio; uma tarefa por regra) |
| I50 | banco | tabela | Ações do PDI (development_plan_actions) e aviso 'Ação do PDI vencendo' | tabela 20251223123126_bc9dcc3a-7d2a-4205-99b0-3dc91ca837b0.sql:53-70 (título, tipo, prioridade, status, prazo, evidência, xp_reward 50); modelo de aviso pdi_action_due 20251225230238_0f975e88-ad46-43fc-8b20-3fbe8fe213e0.sql:126 e 20261243000000_reconcilia_catalogo_perdido.sql:181; contagem para conquista 20261243010000_conquista_desbloqueada_no_servidor.sql:106-109; serviços src/services/developmentPlanService.ts:107,169, pdiService.ts, highPotentialService.ts, oneOnOnePreparationService.ts | usado | descartar | promo-tarefas no sistema dono do PDI (provável DP V3; decisão pendente) | sql/promo_tarefas_modelo.sql:356-404 e :717-796; src/hooks/tasks/useWorkItemNotifications.ts |
| I51 | banco | tabela | Itens de ação do 1:1 (checkins.action_items) | coluna JSONB 20251220144518_06856092-4043-44fe-8da4-8f9501335d42.sql:233 (tabela checkins :224-239, xp_reward 50); formato src/services/checkinsService.ts:41-44 (id, texto, concluído); tela src/pages/Checkins.tsx | usado | descartar | promo-tarefas (cada combinado vira tarefa atribuída pelo chefe, origem 'atribuida') | sql/promo_tarefas_modelo.sql:356-404 e :550-561 (origem atribuida) |
| I52 | edges | edge_function | Edge competency-alerts: nota de 'Resolução de Problemas' calculada pelas quests concluídas | supabase/functions/competency-alerts/index.ts:28-32,64-69,103-110,160-163,253-313 (chamada pela tela via src/hooks/useCompetencyAlerts.ts) | usado | so_ideia | Task Gifts camada de pontos (lê tarefa.concluida dos sistemas) |  |
| I53 | edges | edge_function | Edge trail-recommendations: manda as quests concluídas e o contador quests_completed para a IA | supabase/functions/trail-recommendations/index.ts:44-48,128-132,152,180,188,198,229 (chamada por src/components/TrailRecommendations.tsx:57 e src/components/manager/TeamCompetencyDashboard.tsx:82) | usado | so_ideia | Task Gifts camada de pontos |  |
| I54 | edges | edge_function | Edge churn-prediction: usa quests_completed como sinal de desengajamento | supabase/functions/churn-prediction/index.ts:12-29,70-73,146-163,168-180 (chamada por src/services/churnPredictionService.ts e src/hooks/useChurnPrediction.ts) | usado | adaptar | Task Gifts camada de pontos |  |
| I55 | edges | edge_function | Edge ai-coach: texto fixo e contexto falam de quests e missões | supabase/functions/ai-coach/index.ts:14-31 (quests na 24, missões na 28),126; supabase/functions/_shared/contracts/ai-coach.ts:35; src/hooks/useAICoach.ts:167 (manda profile.quests_completed) | usado | so_ideia | Task Gifts camada de pontos (texto do coach) |  |
| I56 | edges | componente_ui | Lista de eventos de webhook com task.completed, task.overdue e quest.completed (ninguém emite) | src/pages/WebhookSubscriptionNew.tsx:18-27; src/components/webhooks/EditWebhookDialog.tsx:15-24 | morto | descartar | contrato de evento (promo-tarefas contratos/) | contratos/registro.json:341-370 (tarefa.atrasada v1, tarefa.atualizada, tarefa.cancelada v1); contratos/eventos/tarefa.concluida/v2.json; contratos/eventos/tarefa.reaberta/v1.json |
| I57 | edges | teste | Teste de criação de webhook que marca task.completed | src/test/webhookCriacaoReplace.test.tsx:34-39 | usado | descartar | Task Gifts (ajustar se a lista mudar) |  |
| I58 | edges | edge_function | Edge webhook-dispatcher: entrega de webhook de saída assinado, com novas tentativas e chave dupla na troca de chave | supabase/functions/webhook-dispatcher/index.ts:52-98,105-196,218-241,274-278; supabase/functions/_shared/contracts/webhook-dispatcher.ts:1-60,186-205 | parcial | descartar | nenhum (o promo-tarefas já cobre) | edge/eventos-despachante/index.ts:1-25; edge/_shared/promo-tarefas/eventos.ts:122-184 (despacharLote); sql/promo_eventos_modelo.sql:27-45,84-111 (evento_destinos com max_tentativas=7, outbox_entregas com proxima_tentativa_em); edge/_shared/promo-tarefas/assinatura.ts:9-11,64-92 |
| I59 | edges | edge_function | Edge push-outbox-dispatcher: aviso no celular respeitando preferência por tipo, horário de silêncio e aparelho desativado | supabase/functions/push-outbox-dispatcher/index.ts:44-51,59-73,75-88,90-100,139-147,149-159,183-197,216-244 | usado | so_ideia | promo-tarefas edge/sql (aviso de tarefa, plano etapa 29) ou o canal do Zapp | sql/promo_tarefas_modelo.sql:375-376,516-517 (lembrar_em/avisado_em existem, mas nenhum job dispara o lembrete) |
| I60 | edges | servico | Biblioteca _shared/webhookSecurity.ts: HMAC com janela contra repetição e reserva de idempotência com chave tirada do conteúdo | supabase/functions/_shared/webhookSecurity.ts:15,21,44-82,84-117,119-125,133-184,186-209 | morto | so_ideia | promo-tarefas edge (adaptador de entrada para quem não manda evento_id: Bitrix/n8n na transição, plano etapas 178, 183, 185) | edge/_shared/promo-tarefas/assinatura.ts:64-92,125-160 (inclui o modo 'transicao', que aceita assinatura só do corpo); edge/_shared/promo-tarefas/inbox.ts:19-47; sql/promo_tarefas_modelo.sql:471-480,919-922 (tarefa_inbox com evento_id como chave, insert com on conflict do nothing); edge/testes/idempotencia.test.ts |
| I61 | edges | tabela | Tabela webhook_idempotency | supabase/migrations/20260520163657_25dfdf55-387e-4b6a-87a8-b1fb2491ce04.sql:1-24; supabase/migrations/20260728204549_157d9c62-d7e3-462a-b546-bd93b8a2e0a0.sql:1-7 | morto | descartar | nenhum | sql/promo_eventos_modelo.sql:118 (evento_inbox); sql/promo_tarefas_modelo.sql:471 (tarefa_inbox) |
| I62 | edges | regra_de_negocio | Regra: penalidade de tarefa só o servidor aplica, e nunca com valor negativo | supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:9-27 | usado | copiar | Task Gifts camada de pontos (desconto por tarefa.atrasada, plano etapas 166-167) | sql/promo_tarefas_modelo.sql:700-816 (tarefas_varrer_atrasos publica tarefa.atrasada; o desconto em si é do Task Gifts) |
| I63 | edges | servico | Chamada de navegador a apply_task_penalty que o banco agora recusa | src/services/positionsService.ts:355-378; src/hooks/usePositions.ts:204-226 (useApplyPenalty); src/test/positionsService.test.ts:245-268 | morto | descartar | Task Gifts (remover junto com task_scores) |  |
| I64 | edges | teste | Teste de banco das forjas: penalidade de tarefa (permissão e valor negativo) | scripts/db-tests/esquema-forjas-criticas.sql:29-53; scripts/db-tests/forjas-criticas.sql:8,25-35,76-90,92-111 | usado | adaptar | Task Gifts camada de pontos (teste de quem recebe tarefa.atrasada) | scripts/testar-banco.sh:1-104 (mesma ideia de Postgres descartável); edge/testes/prazo.test.ts |
| I65 | edges | regra_de_negocio | Regra: raspadinha com origem 'task' só concedida pelo servidor (e o teste) | supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:250-253; scripts/db-tests/forjas-criticas.sql:255-300 (caso 'origem task aceita do cliente' nas linhas 276-277) | parcial | so_ideia | Task Gifts camada de pontos |  |
| I66 | edges | teste | Regra e teste: resgate de missão só concluída, uma única vez e só pelo dono | scripts/db-tests/missao-e-kudos.sql:1-41,85-96; scripts/db-tests/esquema-missao-kudos.sql:1-18; supabase/migrations/20261232010000_missao_e_kudos_no_servidor.sql:27-66; src/services/missionsService.ts:170 | usado | adaptar | Task Gifts camada de pontos (missões ligadas a conjuntos de tarefas, plano etapa 172) |  |
| I67 | edges | teste | Banco de teste descartável scripts/db-tests (rodar.sh + README) | scripts/db-tests/rodar.sh:1-37; scripts/db-tests/README.md:1-81 | usado | descartar | nenhum | scripts/testar-banco.sh:1-104 (aplica sql/*.sql duas vezes em dois bancos, motor docker ou local, e roda edge/testes e as bancadas) |
| I68 | edges | migration | Jobs agendados (pg_cron): nenhum job de tarefa | supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:84-182; supabase/migrations/20260712115320_24a903a0-f49b-4374-b87b-b0775838c874.sql:23-44; supabase/migrations/20260712222009_147eee74-b689-46b7-b92b-d903d1e4754b.sql (check_sla_breaches_and_alert) | so_doc | descartar | nenhum | sql/promo_tarefas_modelo.sql:717-816 (tarefas_varrer_atrasos); plano etapa 32 para recorrência |
| I69 | edges | edge_function | Edge bitrix24-webhook (removida na PR #54): tarefa do Bitrix concluída fecha quest e daria XP | supabase/functions/bitrix24-webhook/index.ts@e1b0f368d~1:74-91,93-111,113-126,186-195,299-359 (rpc inexistente add_user_xp na 339) | removido | so_ideia | promo-tarefas edge (adaptador Bitrix→tarefas-inbox só durante a transição, plano etapas 183 e 185) | edge/tarefas-inbox/index.ts:1-22; edge/_shared/promo-tarefas/inbox.ts:19-47; sql/promo_tarefas_modelo.sql:894-1022 (tarefas_processar_evento) |
| I70 | edges | tabela | Tabela bitrix24_sync_mappings (de-para Bitrix ↔ local) | supabase/migrations/20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:16-29 | morto | so_ideia | promo-tarefas (migração das 107 tarefas avulsas, plano etapa 185) ou chave_idempotencia 'bitrix:<id>' | sql/promo_tarefas_modelo.sql:395,406-407 (chave_idempotencia text com índice único); ref_tipo/ref_id (382-383) são uuid e não cabem o ID numérico do Bitrix |
| I71 | edges | tabela | Tabelas bitrix24_tokens e bitrix24_webhook_logs (sobras da integração Bitrix) | supabase/migrations/20251213235240_d90d4919-c9a1-4cc8-9eeb-698f19ba1fb8.sql:1-13,30-39 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:471-480 (tarefa_inbox guarda o evento recebido e o resultado) |
| I72 | edges | edge_function | Edge bitrix24-api, módulo tasks (removida): criar, ler, atualizar, apagar e concluir tarefa no Bitrix | supabase/functions/bitrix24-api/index.ts@e1b0f368d~1:111-135,229-262 | removido | descartar | nenhum |  |
| I73 | edges | edge_function | Edge bitrix24-oauth (removida) | supabase/functions/bitrix24-oauth/index.ts@e1b0f368d~1:20-180 | removido | descartar | nenhum |  |
| I74 | edges | edge_function | Edge external-api (removida): API de tarefas para sistemas de fora | supabase/functions/external-api/index.ts@e1b0f368d~1:26,48,79-116,296-302,326-367,369-392,394-411,413-439,441-461 | removido | so_ideia | promo-tarefas edge tarefas-api (plano etapa 38) | edge/tarefas-api/index.ts:1-19; edge/_shared/promo-tarefas/api.ts:1-61; sql/promo_tarefas_modelo.sql:1023-1168 (tarefas_api_atualizar/listar com versao e campos travados) |
| I75 | edges | edge_function | Edge external-webhook (removida): eventos task.* de entrada, em lote, com penalidade | supabase/functions/external-webhook/index.ts@e1b0f368d~1:60-76,78-90,108-162,239-265,270-322,324-342,344-370,372-403,405-425,617-675,745-768,770-795,797-825 | removido | so_ideia | promo-tarefas edge tarefas-inbox (lote para a migração, plano etapa 185) e camada de pontos (retrabalho/rejeição) | edge/_shared/promo-tarefas/inbox.ts:19-47; sql/promo_tarefas_modelo.sql:894-1022; sql/promo_tarefas_modelo.sql:563-672 (tarefas_publicar_ponte e tarefas_registrar_evento, a saída) |
| I76 | edges | tabela | Tabela external_tasks (tarefas vindas de fora com valor de ponto por tarefa) | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:66-90,97,121-126,137-139; supabase/migrations/20260306000250_9e08c853-f542-4a34-95f3-606b6857f06e.sql:1-6 | morto | so_ideia | Task Gifts camada de pontos (tabela de pesos, plano etapas 168-169) e promo-tarefas (chave_idempotencia por origem externa) | sql/promo_tarefas_modelo.sql:356-404 (tarefas, sem campo de ponto, de propósito) |
| I77 | edges | funcao_sql | Função process_external_task: liga a tarefa à pessoa pelo e-mail e cria task_score | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:174-227 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:362 (responsavel_id = colaborador do DP V3) |
| I78 | edges | regra_de_negocio | Função complete_external_task: tabela de ganho e perda por desfecho (no prazo, atrasada, retrabalho, rejeitada) | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:229-327 | morto | so_ideia | Task Gifts camada de pontos (plano etapas 165-168) | contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis, prazo, regra_id); contratos/eventos/tarefa.atrasada/v1.json (dias_uteis_atraso) |
| I79 | edges | funcao_sql | Chaves de API externas e validate_api_key | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:1-31,99-108,141-172; supabase/migrations/20260728205541_a9eda956-7c86-4797-a55a-f6b543975fc2.sql:1-20; supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:1896-1925 | morto | descartar | nenhum | edge/_shared/promo-tarefas/assinatura.ts:64-92,165-167 (segredos em variável de ambiente, HMAC com carimbo de tempo) |
| I80 | edges | pagina | Tela 'Chaves de API' e job semanal de troca de chave, para uma API de tarefas que não existe mais | src/pages/ApiKeysAdmin.tsx:1-268; src/components/admin/CreateApiKeyDialog.tsx:20,46; src/services/apiKeysService.ts:48-86; src/App.tsx:329; src/pages/AdminPanel.tsx:189; supabase/migrations/20260728210216_01d79f58-57ea-48d9-a859-ef3ddf891190.sql:139-190 (check_api_key_rotation_overdue e job 'api-key-rotation-overdue-weekly'); supabase/migrations/20261228160000_habilita_criacao_de_chave_de_api.sql:1-25 | usado | descartar | Task Gifts (remover junto com external_api_keys) | edge/_shared/promo-tarefas/assinatura.ts:165-167 (segredo por sistema, em variável de ambiente) |
| I81 | edges | servico | Serviço createBitrixTaskScore/getBitrixTaskScore e coluna task_scores.bitrix_task_id | src/services/positionsService.ts:460-497; supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:49-58 | morto | descartar | nenhum |  |
| I82 | edges | servico | Esquema Bitrix24WebhookSchema (removido) | supabase/functions/_shared/validation.ts@e1b0f368d~1:56-70 | removido | so_ideia | promo-tarefas edge (adaptador Bitrix temporário, se for feito) | edge/_shared/promo-tarefas/eventos.ts:46-93 (EnvelopeSchema/lerEnvelope) |
| I83 | edges | servico | Contador quests_completed: hoje sobe pela tela 'Minhas Missões' e alimenta três edges | src/services/questsService.ts:217-262 (completeQuest chama incrementQuestsCompleted na 261); src/services/profilesService.ts:264-327; src/hooks/useQuests.ts:236-245; src/pages/MinhasMissoes.tsx:11,23 | usado | descartar | Task Gifts (sai com as quests de tarefa; trocar pela contagem do extrato de pontos, plano etapas 164-165) | contratos/eventos/tarefa.concluida/v2.json |
| I84 | edges | doc | Documentação das edges de tarefa removidas | docs/estado/05-edge-functions.md:10,17,44-46,56,58,226; ESTADO_ATUAL.md:5-12,273-274,308-310 | so_doc | so_ideia | doc (referência para o plano de migração Bitrix) |  |
| I85 | front-logica | tipo_ts | Tipo PositionTaskTemplate (modelo de tarefa por cargo) | src/services/positionsService.ts:24-42 | parcial | adaptar | promo-tarefas sql (regras_tarefa + recorrencia, etapas 32 A-32 e 171 C-08); valores de XP/penalidade vao para a tabela de pesos da camada de pontos do Task Gifts (etapa 169 C-06) | sql/promo_tarefas_modelo.sql:317-349 (regras_tarefa: sla_horas_uteis, checklist_modelo, prioridade low/medium/high/urgent na linha 340); src/hooks/tasks/recorrencia.ts:13-50 (mesma regra daily/weekly/monthly) |
| I86 | front-logica | servico | CRUD de modelos de tarefa (getTaskTemplates/createTaskTemplate/updateTaskTemplate/deleteTaskTemplate) | src/services/positionsService.ts:172-233 | usado | descartar | promo-tarefas (tela de modelos A-33, etapa 33, e regras recorrentes da etapa 171) | sql/promo_tarefas_modelo.sql:317-349 (regras_tarefa); ainda sem tela de modelos no front |
| I87 | front-logica | hook | Hooks de modelos de tarefa (useTaskTemplates, useCreateTaskTemplate, useUpdateTaskTemplate, useDeleteTaskTemplate) | src/hooks/usePositions.ts:67-119 | usado | descartar | promo-tarefas front (tela de modelos A-33) |  |
| I88 | front-logica | regra_de_negocio | Valores padrao do modelo de tarefa (TEMPLATE_FORM_PADRAO) | src/components/admin/PositionsManager.tsx:30-42 | usado | so_ideia | Task Gifts camada de pontos (rascunho inicial da tabela de faixas, etapa 168 C-05) |  |
| I89 | front-logica | componente_ui | Aba 'Tarefas' da gestao de cargos (formulario inline + lista de modelos + confirmacao de exclusao) | src/components/admin/PositionsManager.tsx:97-117,138-168,196-198,268-405,455-470 | usado | so_ideia | promo-tarefas front (tela de modelos A-33) e Task Gifts (exibir o valor da tarefa no extrato, etapa 175 C-12) |  |
| I90 | front-logica | componente_ui | TaskTemplateFormDialog | src/components/positions/TaskTemplateFormDialog.tsx:1-82 | morto | descartar | nenhum |  |
| I91 | front-logica | servico | Cargos: tipo Position, CRUD, usePositions/useActivePositions/useCreate/Update/DeletePosition e PositionFormDialog | src/services/positionsService.ts:12-22,110-170; src/hooks/usePositions.ts:6-65; src/components/positions/PositionFormDialog.tsx:1-56 | usado | descartar | Departamento Pessoal V3 (fonte unica de cargo) lido pelo promo-tarefas via acesso_usuario (etapa 8 A-08) | sql/promo_tarefas_modelo.sql:24-33 (acesso_usuario: colaborador, departamento, chefe; cargo ainda nao tem coluna) |
| I92 | front-logica | servico | Cargo do usuario (user_positions: getUserPositions/assignUserPosition/removeUserPosition + hooks) | src/services/positionsService.ts:44-54,235-278; src/hooks/usePositions.ts:121-158 | usado | descartar | DP V3 + promo-tarefas (responsavel por papel, etapa 8 A-08; troca de cargo, etapa 36 A-36) | sql/promo_tarefas_modelo.sql:24-33 |
| I93 | front-logica | tipo_ts | Tipo TaskScore (tarefa pontuada) com status pending/on_time/late/rejected/rework | src/services/positionsService.ts:56-78 | parcial | adaptar | Task Gifts camada de pontos (extrato por sistema_dono + tarefa_dono_id, etapas 164 C-01 e 165 C-02) | contratos/registro.json:341-425 (tarefa.atrasada v1, tarefa.cancelada v2, tarefa.concluida v2, tarefa.reaberta v1); src/hooks/tasks/workItem.types.ts:1-9 (status e prioridade) |
| I94 | front-logica | hook | Leitura de tarefas pontuadas (getTaskScores/getMyTaskScores + useTaskScores/useMyTaskScores) | src/services/positionsService.ts:280-304; src/hooks/usePositions.ts:160-173 | morto | descartar | Task Gifts camada de pontos (tela de extrato, etapa 175 C-12) | src/hooks/tasks/useMyWorkItems.ts:186 (useMyWorkItems = Minhas tarefas) |
| I95 | front-logica | servico | createTaskScore (criar tarefa pontuada a mao) | src/services/positionsService.ts:306-323 | morto | descartar | nenhum | src/hooks/tasks/useMyWorkItems.ts:139,266 (generateClientTaskId e criacao com chave de idempotencia) |
| I96 | front-logica | servico | completeTaskScore + useCompleteTaskScore (concluir e pontuar pelo navegador) | src/services/positionsService.ts:325-338; src/hooks/usePositions.ts:175-194 | morto | adaptar | Task Gifts camada de pontos consumindo tarefa.concluida/reaberta (etapa 165 C-02) | sql/promo_tarefas_modelo.sql:550-560 (tarefas_origem: regra/propria/atribuida) e :563-635 (tarefas_publicar_ponte publica o evento) |
| I97 | front-logica | funcao_sql | Regras do RPC complete_task_score (valor, papeis e antifraude) | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-330 | morto | so_ideia | Task Gifts camada de pontos (regras de credito e debito da etapa 165 C-02 e 166 C-03); promo-tarefas (aprovacao/devolucao por gestor, etapa 26 A-26) | sql/promo_tarefas_modelo.sql:107 (tarefas_pode_mudar_prazo) e :717-811 (tarefas_varrer_atrasos) |
| I98 | front-logica | servico | Historico de penalidades (getTaskPenalties + useTaskPenalties) | src/services/positionsService.ts:80-91,340-354; src/hooks/usePositions.ts:196-202 | usado | adaptar | Task Gifts camada de pontos (extrato com debitos, etapas 166 C-03 e 175 C-12) |  |
| I99 | front-logica | servico | Penalidade manual (applyPenalty + RPC apply_task_penalty + useApplyPenalty) | src/services/positionsService.ts:356-379; src/hooks/usePositions.ts:204-226 | morto | so_ideia | Task Gifts camada de pontos (ajuste manual/contestacao com 2o aprovador, etapa 175 C-12) |  |
| I100 | front-logica | servico | Regras de penalidade (tipo PenaltyRule, getPenaltyRules/updatePenaltyRule/createPenaltyRule + hooks) | src/services/positionsService.ts:93-108,381-425; src/hooks/usePositions.ts:228-265 | parcial | adaptar | Task Gifts camada de pontos (tabela de faixas por dia util de atraso, etapa 168 C-05) | sql/promo_tarefas_modelo.sql:717-811 (tarefas_varrer_atrasos publica tarefa.atrasada com dias_uteis_atraso; comentario em :698-716) |
| I101 | front-logica | dado | Regras de penalidade de fabrica (6 linhas semeadas) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:318-325 | parcial | so_ideia | Task Gifts camada de pontos (rascunho da tabela de faixas, etapa 168 C-05) |  |
| I102 | front-logica | componente_ui | Tela de regras de penalidade (PenaltyRulesManager) | src/components/admin/PenaltyRulesManager.tsx:20-347 | usado | so_ideia | Task Gifts camada de pontos (tela da tabela de faixas com 2o aprovador, etapa 168) |  |
| I103 | front-logica | servico | Indicadores de tarefas por pessoa (getUserTaskStats + useUserTaskStats) | src/services/positionsService.ts:427-458; src/hooks/usePositions.ts:267-274 | morto | so_ideia | Task Gifts camada de pontos (resumo do extrato, etapa 175) e paineis E-01 (etapa 192) | src/hooks/tasks/workItemAggregates.ts:21-50,270-300 (KpiSnapshot e kpis) |
| I104 | front-logica | servico | Integracao Bitrix orfa (createBitrixTaskScore/getBitrixTaskScore) | src/services/positionsService.ts:460-497 | morto | descartar | nenhum |  |
| I105 | front-logica | teste | Testes do servico de cargos, modelos, pontuacao e penalidades | src/test/positionsService.test.ts:1-344 | usado | so_ideia | Task Gifts camada de pontos (testes do extrato) |  |
| I106 | front-logica | teste | Testes de tela de cargos/modelos (confirmacao de exclusao e dialogo de cargo) | src/test/acaoDestrutivaConfirma.test.tsx:1-61; src/test/cargoDialogoTela.test.tsx:1-54 | usado | descartar | nenhum |  |
| I107 | front-logica | regra_de_negocio | Gancho da guerra de departamentos por tarefa (espelho TS + gatilho SQL war_hook_task_scores) | src/lib/warAutoHooks.ts:17-26,68-72,153-172; supabase/migrations/20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:73-101 | morto | adaptar | Task Gifts camada de pontos (disparar a partir do credito aceito, etapa 165 C-02) |  |
| I108 | front-logica | regra_de_negocio | Catalogo de metricas da guerra com peso de tarefa | src/components/war/DepartmentWarConfigDialog.tsx:59-60; src/components/war/WarLiveFeed.tsx:71; src/pages/DepartmentWarPage.tsx:432 | usado | so_ideia | Task Gifts camada de pontos (pesos por tipo, etapa 169 C-06) |  |
| I109 | front-logica | regra_de_negocio | Dano no chefao por tarefa (espelho evaluateTaskScoreDamage + gatilho SQL boss_hook_task_scores) | src/lib/bossAutoHooks.ts:122-150; supabase/migrations/20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82-104 | morto | adaptar | Task Gifts camada de pontos (gancho a partir do credito aceito) |  |
| I110 | front-logica | regra_de_negocio | Dano base e planejador do chefao por tarefa | src/lib/bossBattle.ts:18,34; src/lib/bossBattlePlanner.ts:30,40,113 | usado | adaptar | Task Gifts camada de pontos (calibrar com o ritmo real vindo dos eventos de tarefa) | src/hooks/tasks/workItemAggregates.ts:270-300 (kpis: concluidas por periodo) |
| I111 | front-logica | servico | registrarDanoNoChefao com origem task_score | src/services/bossBattleService.ts:110-135; src/services/positionsService.ts:332-336 | parcial | adaptar | Task Gifts camada de pontos |  |
| I112 | front-logica | regra_de_negocio | Pacote de figurinhas por tarefa no prazo (espelho evaluateTaskScorePack + gatilho SQL card_pack_hook_task_scores) | src/lib/cardPackTriggers.ts:25,68-92; supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:37-57 | morto | adaptar | Task Gifts camada de pontos |  |
| I113 | front-logica | componente_ui | Rotulos de tarefa nos premios do jogo (aviso, preferencia, pacote, chefao) | src/lib/cardPackNotifications.ts:37; src/components/GameNotificationPreferences.tsx:32; src/components/cards/PackList.tsx:10,46; src/pages/BossBattlePage.tsx:57,254; src/services/tradingCardsService.ts:6 | usado | so_ideia | Task Gifts camada de pontos (avisos de premio) |  |
| I114 | front-logica | componente_ui | Cartao de fontes de dano do chefao (task_score) | src/components/boss/BossDamageSourcesCard.tsx:12-15 | usado | so_ideia | Task Gifts camada de pontos |  |
| I115 | front-logica | funcao_sql | Casas de tarefa do bingo de missoes (tasks_completed, tasks_on_time, tasks_no_rework) | supabase/migrations/20260806232000_bingo_rpcs_only.sql:9-29,121-123; src/pages/BingoPage.tsx:140,170; src/services/bingoService.ts:19 | parcial | adaptar | Task Gifts camada de pontos (contar pelo extrato de creditos aceitos, etapa 172 C-09) |  |
| I116 | front-logica | tabela | Coluna tasks_completed do cache do ranking (leaderboard_cache) | supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:47,57-60 | morto | descartar | Task Gifts camada de pontos (se o ranking precisar, ler do extrato) |  |
| I117 | front-logica | teste | Testes de simulacao dos ganchos de tarefa (guerra, chefao, figurinhas) | src/test/warAutoHooks.simulation.test.ts:1-283; src/test/bossAutoHooks.simulation.test.ts:1-174; src/test/cardPackTriggers.simulation.test.ts:1-182; src/test/cardPackNotifications.simulation.test.ts:1-67 | usado | adaptar | Task Gifts camada de pontos (testes dos ganchos sobre o evento) |  |
| I118 | front-logica | tipo_ts | Tipos de quest (Quest, QuestStep, QuestAssignment, QuestStatus, QuestDifficulty) | src/services/questsService.ts:10-29 | usado | so_ideia | Task Gifts (missoes continuam no Task Gifts, ligadas a tarefas pela etapa 172 C-09) | sql/promo_tarefas_modelo.sql:425-435 (tarefa_checklist); src/hooks/tasks/workItemExtra.types.ts:5-16 (ItemChecklist) |
| I119 | front-logica | servico | CRUD e leitura de quests (getAll/getById/getByCreator/create com auditoria/update/delete/archive/activate/getAssignments/getUserAssignments) | src/services/questsService.ts:31-115,161-179 | usado | so_ideia | Task Gifts (etapa 172 C-09) |  |
| I120 | front-logica | servico | Etapas da quest (getSteps/createStep/createSteps/deleteSteps) | src/services/questsService.ts:117-158 | parcial | so_ideia | promo-tarefas sql (checklist_modelo) para o 'fazer'; Task Gifts para o passo da missao | sql/promo_tarefas_modelo.sql:336 (checklist_modelo) e :985-987 (copia o checklist do modelo para a tarefa); src/hooks/tasks/checklistObrigatorio.ts:65-72 (checklistDoModelo) |
| I121 | front-logica | servico | Atribuir quest + aviso 'nova quest atribuida' (assignQuest, notifyQuestAssigned) | src/services/questsService.ts:181-202; src/services/notificationsService.ts:131-139 | usado | so_ideia | promo-tarefas (aviso 'atribuida a voce', etapa 29 A-29) | src/hooks/tasks/useWorkItemNotifications.ts:97-208 (so lembrete/adiar/concluir pelo aviso); src/hooks/tasks/colaboracao.ts:39 (gera evento tarefa.delegada, sem aviso ao novo responsavel) |
| I122 | front-logica | servico | Avancar etapa da quest (updateProgress) | src/services/questsService.ts:204-215 | usado | adaptar | Task Gifts (avanco automatico por tarefa concluida, etapa 172 C-09) | src/hooks/tasks/checklistObrigatorio.ts:60-63 (alternarItem) |
| I123 | front-logica | servico | Concluir quest com credito unico (completeQuest) | src/services/questsService.ts:217-296 | usado | adaptar | Task Gifts camada de pontos (padrao 'efeito so com credito novo' ao processar tarefa.concluida, etapa 165) |  |
| I124 | front-logica | servico | Estatisticas de quest (getAssignmentsByUser, getQuestStats) | src/services/questsService.ts:298-325 | usado | so_ideia | Task Gifts (painel da missao) | src/hooks/tasks/workItemAggregates.ts:270-300 (kpis) |
| I125 | front-logica | hook | Hooks de leitura de quest (questKeys, useQuests, useQuest, useMyQuests, useQuestSteps, useQuestAssignments, useMyAssignments, useQuestStats) | src/hooks/useQuests.ts:9-82 | usado | descartar | Task Gifts | src/hooks/tasks/useMyWorkItems.ts:66-77 (workItemsKey) |
| I126 | front-logica | hook | Criacao atomica de quest com etapas (useCreateQuest, etapa 164 do Task Gifts) | src/hooks/useQuests.ts:85-133 | usado | so_ideia | promo-tarefas front (criar tarefa com checklist) | src/hooks/tasks/useMyWorkItems.ts:139,266 (generateClientTaskId); sql/promo_tarefas_modelo.sql:406-407 (indice unico de chave_idempotencia) |
| I127 | front-logica | hook | Edicao de quest que apaga e recria etapas (useUpdateQuest) | src/hooks/useQuests.ts:135-171 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:1184 (update por coluna em tarefa_checklist: item, posicao, feito) |
| I128 | front-logica | hook | Mutacoes de estado e progresso (useDeleteQuest, useArchiveQuest, useActivateQuest, useAssignQuest, useUpdateQuestProgress, useCompleteQuest) | src/hooks/useQuests.ts:173-259 | usado | descartar | Task Gifts |  |
| I129 | front-logica | servico | Validacao zod da quest (questFormSchema, questStepSchema) | src/lib/validations.ts:111-157,362 | parcial | adaptar | promo-tarefas front (validacao do modelo e do checklist, etapa 33 A-33) | src/hooks/tasks/colaboracao.ts:48 (MAX_COMENTARIO) e :101 (validarAnexo) |
| I130 | front-logica | pagina | Pagina Criar missao (QuestBuilder) | src/pages/QuestBuilder.tsx:24-622; src/App.tsx:57,269; src/lib/routes.ts:166 | usado | so_ideia | promo-tarefas front (tela de modelos A-33) e Task Gifts (missao ligada a tarefas, etapa 172) |  |
| I131 | front-logica | regra_de_negocio | Validacao por passo do assistente (validarEtapa, focarCampoDoErro) | src/pages/QuestBuilder.tsx:46-60 | usado | so_ideia | promo-tarefas front |  |
| I132 | front-logica | regra_de_negocio | Prazo e limite de participantes da quest (deadline_days, max_participants) | src/pages/QuestBuilder.tsx:99,186-189,337; src/components/quest-builder/QuestFormSections.tsx:110-190; src/components/manager/QuestStatsModal.tsx:100-106 | parcial | adaptar | Task Gifts (passo com 'ate a data Z', etapa 172) e promo-tarefas (prazo real da tarefa) | src/hooks/tasks/prazoUtil.ts:39-61 (prazoDoSla/statusSla em horas uteis) |
| I133 | front-logica | componente_ui | Secoes do formulario da quest (BasicInfoSection, AdvancedSection, StepsSection) | src/components/quest-builder/QuestFormSections.tsx:36-211 | usado | descartar | Task Gifts | src/components/tasks/shared/new-task/ (TaskTitleField, PrioritySegment, PrazoField) |
| I134 | front-logica | componente_ui | Editor de etapas (QuestStepEditor) | src/components/quest-builder/QuestStepEditor.tsx:20-180 | usado | so_ideia | promo-tarefas front (editor de checklist_modelo, etapa 33 A-33) | src/hooks/tasks/checklistObrigatorio.ts:22-72 (regras do checklist, sem editor de modelo) |
| I135 | front-logica | componente_ui | Previa da quest (QuestPreview) | src/components/quest-builder/QuestPreview.tsx:33-179 | usado | descartar | nenhum | src/components/tasks/shared/new-task/TaskPreview.tsx |
| I136 | front-logica | componente_ui | Seletor de icone (IconPicker) | src/components/quest-builder/IconPicker.tsx:24-74 | usado | descartar | nenhum |  |
| I137 | front-logica | hook | Rascunho local com validade (useDraftAutosave) | src/hooks/useDraftAutosave.ts:1-74 | usado | descartar | nenhum | src/hooks/tasks/useWorkItemDraft.ts:238-430 (rascunho da tarefa com conflito remoto); src/components/tasks/shared/new-task/rascunhoDaCaptura.ts |
| I138 | front-logica | pagina | Pagina Minhas missoes (lado do colaborador) | src/pages/MinhasMissoes.tsx:19-199; src/App.tsx:101,310; src/lib/routes.ts:114 | usado | so_ideia | Task Gifts (mostrar o passo cumprido por tarefas, etapa 172) e promo-tarefas front (checklist no painel, etapa 6 A-06) | src/hooks/tasks/checklistObrigatorio.ts:22-48 (progressoChecklist, podeConcluir); src/components/tasks/shared/WorkItemSheet.tsx |
| I139 | front-logica | componente_ui | Lista de quests do gestor (QuestsList) | src/components/manager/QuestsList.tsx:16-150 | usado | descartar | Task Gifts |  |
| I140 | front-logica | componente_ui | Dialogo de atribuir quest (AtribuirQuestDialog) | src/components/manager/AtribuirQuestDialog.tsx:30-120 | usado | so_ideia | promo-tarefas front (escolha de responsavel, etapa 7 A-07) | src/hooks/tasks/colaboracao.ts:17-46 (delegar com recusas) |
| I141 | front-logica | componente_ui | Modal de estatisticas da quest (QuestStatsModal) | src/components/manager/QuestStatsModal.tsx:21-116 | usado | descartar | Task Gifts |  |
| I142 | front-logica | componente_ui | Busca global de quests | src/components/GlobalSearch.tsx:67,113-117,146-147,180 | usado | descartar | nenhum |  |
| I143 | front-logica | servico | Auditoria de quest (logQuestCreated, logQuestCompleted e acoes declaradas) | src/services/auditService.ts:12-16,184-203 | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:459-470,636-670 (tarefa_eventos + tarefas_registrar_evento) |
| I144 | front-logica | servico | Credito e contador de quests no perfil (completeQuestAssignment, incrementQuestsCompleted) | src/services/profilesService.ts:264-270,322-328 | usado | so_ideia | Task Gifts camada de pontos |  |
| I145 | front-logica | funcao_sql | Extrato idempotente da economia (economy_grants + economy_credit + economy_reward_source) | supabase/migrations/20261230000000_economia_valor_no_servidor.sql:34-62,218-310; supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:64-170 | usado | adaptar | Task Gifts camada de pontos (base do extrato das etapas 164 C-01, 165 C-02, 166 C-03 e 175 C-12) |  |
| I146 | front-logica | regra_de_negocio | Conquistas por quests concluidas (checkQuestAchievements) | src/services/achievementsService.ts:244-270 | usado | so_ideia | Task Gifts camada de pontos (conquistas por tarefas atribuidas/de regra concluidas) |  |
| I147 | front-logica | teste | Testes do servico de quest (inclui credito unico) | src/test/questsService.test.ts:1-150; src/test/questCreditadaUmaVez.test.ts:1-92 | usado | adaptar | Task Gifts camada de pontos (teste 'evento repetido nao repete efeito') | src/hooks/tasks/__tests__/useMyWorkItems.idempotencia.test.tsx |
| I148 | front-logica | teste | Testes de tela da quest (criar, editar, rascunho, descarte, passos, atribuir, minhas missoes, busca) | src/test/questCriaAtomica164.test.tsx:1-95; src/test/questBuilderEdicao.test.tsx:1-210; src/test/questBuilderDescarte.test.tsx:1-151; src/test/questBuilderRascunho149.test.tsx:1-119; src/test/questBuilderEtapas157.test.tsx:1-136; src/test/validacaoQuestBuilderForm.test.ts:1-46; src/test/minhasMissoes.test.tsx:1-93; src/test/atribuirQuest.test.tsx:1-55; src/test/buscaGlobalQuestDestacada.test.tsx:1-62 | usado | descartar | Task Gifts |  |
| I149 | front-logica | design | Historia de Storybook 'Gamification/Quests' | src/stories/gamification/Quests.stories.tsx:1-327 | so_doc | descartar | nenhum |  |
| I150 | front-logica | tipo_ts | Tipos de missao de departamento (DepartmentMission, UserMissionProgress) | src/services/missionsService.ts:6-36 | usado | adaptar | Task Gifts (missao de departamento contando tarefas concluidas do time, etapa 172 C-09) | src/hooks/tasks/recorrencia.ts:13 (mesma regra daily/weekly/monthly) |
| I151 | front-logica | servico | Leitura de missoes e progresso (getMissionsByDepartment, getAllMissions, getUserProgress) | src/services/missionsService.ts:64-114 | usado | descartar | Task Gifts |  |
| I152 | front-logica | servico | Abrir/avancar progresso manual (getOrCreateProgress, updateProgress, useUpdateMissionProgress) | src/services/missionsService.ts:116-162; src/hooks/useMissions.ts:64-75 | morto | descartar | nenhum |  |
| I153 | front-logica | servico | Resgate de recompensa da missao (claimReward) | src/services/missionsService.ts:164-237 | usado | so_ideia | Task Gifts camada de pontos |  |
| I154 | front-logica | regra_de_negocio | Progresso por metrica (incrementByMetricKey) e catalogo de metricas | src/services/missionsService.ts:274-297; src/services/questsService.ts:279; src/services/kudosService.ts:254-255; src/services/trailsService.ts:267-268,318; src/services/attendanceService.ts:295-296 | usado | adaptar | Task Gifts camada de pontos (nova metrica 'tarefa_concluida' alimentada pelo credito aceito, etapa 172) |  |
| I155 | front-logica | hook | Hooks de missoes (useDepartmentMissions, useAllMissions, useClaimMissionReward) | src/hooks/useMissions.ts:14-91 | usado | descartar | Task Gifts |  |
| I156 | front-logica | componente_ui | Widget Missoes diarias (DailyQuests) | src/components/DailyQuests.tsx:13-251 | usado | so_ideia | Task Gifts |  |
| I157 | front-logica | componente_ui | Widget Missoes do departamento (DepartmentMissions) | src/components/DepartmentMissions.tsx:26-264 | usado | so_ideia | Task Gifts |  |
| I158 | front-logica | servico | Dia e virada do dia em Sao Paulo (diaLocal, diaSeguinte, inicioDoDia, tempoAteViradaDoDia) | src/lib/diaLocal.ts:8-52 | usado | descartar | nenhum | src/hooks/tasks/horasUteis.ts:115-129 (diaNoFuso com America/Sao_Paulo); src/lib/localDay.ts |
| I159 | front-logica | teste | Testes de missoes (servico, resgate por RPC, sequencia diaria, dia local) | src/test/missionsService.test.ts:1-371; src/test/missionClaimRpc.test.ts:1-67; src/test/sequenciaDasMissoesDiarias.test.tsx:1-65; src/test/diaLocal.test.ts:1-55 | usado | descartar | Task Gifts | src/hooks/tasks/__tests__/horasUteis.test.ts |
| I160 | front-logica | regra_de_negocio | Taxa de entrega no prazo no score de alto potencial (taskOnTimeRate) | src/services/highPotentialService.ts:30-33,176-183,227-240,278-283 | usado | adaptar | Task Gifts camada de pontos (ler % no prazo do extrato alimentado pelos eventos) | contratos/registro.json:385-405 (tarefa.concluida traz atraso_horas_uteis) |
| I161 | front-logica | regra_de_negocio | Competencia 'resolucao de problemas' por quests concluidas | src/services/competencyService.ts:28-40,85-110 | usado | so_ideia | Task Gifts |  |
| I162 | front-logica | servico | Relatorios de engajamento sobre quests (abandono, dificuldade, conclusoes por dia, top quests) | src/services/engagementReportsService.ts:112-135,216-237,250-256,297-350; src/hooks/useEngagementReports.ts:23,39 | usado | so_ideia | promo-tarefas (paineis de SLA e atrasos, etapas 192 E-01 e 193 E-02) | src/hooks/tasks/workItemAggregates.ts:301-307 (formatLeadTime) |
| I163 | front-logica | hook | Estatisticas pessoais de quests (useQuestStats local da pagina) | src/pages/PersonalStats.tsx:63-77,127 | usado | descartar | Task Gifts |  |
| I164 | front-logica | servico | Sugestao de multiplicador de quests e penalidades (xpBalancingService) | src/services/xpBalancingService.ts:16-160 | usado | so_ideia | Task Gifts camada de pontos (calibrar faixas e teto diario, etapas 168 C-05 e 170 C-07) |  |
| I165 | front-logica | servico | Acoes de postmortem (responsavel, prazo, prioridade, status e contagem de vencidas) | src/services/postmortemActionsService.ts:1-37; src/pages/Postmortems.tsx:45-48,212-263,329-375 | usado | so_ideia | promo-tarefas (etapa 198 E-07) ou manter como ferramenta de TI | src/hooks/tasks/workItemAggregates.ts:52-58 (isOverdue); src/hooks/tasks/workItemFilters.ts:14 (DueFilter 'overdue') |
| I166 | front-logica | servico | Itens de plano de acao (5W2H com status, prioridade e prazo) | src/services/actionPlansService.ts:5-147; src/hooks/useActionPlans.ts:1-59; src/pages/ActionPlans.tsx:1-188 | usado | descartar | Task Gifts (continua como item de gestao de pessoas) |  |
| I167 | front-logica | servico | Acoes de PDI e alerta de acoes vencidas | src/services/developmentPlanService.ts:34-35,158-205; src/services/pdiService.ts:111-125; src/hooks/usePDIAlerts.ts:116-141 | usado | descartar | Task Gifts (continua como item de gestao de pessoas) | src/hooks/tasks/prazoUtil.ts:110-129 (reguaDoPrazo) |
| I168 | front-logica | doc | Documentacao do Bitrix orfao e de task_scores | docs/agentes/regras-dominio.md:12-19; docs/estado/06-integracoes.md:205-210 | so_doc | descartar | doc (atualizar quando a etapa 164 C-01 remover o codigo) |  |
| I169 | front-ui | pagina | Aba 'Cargos, funcoes e tarefas' > sub-aba 'Tarefas por cargo' (lista de modelos de tarefa por cargo) | src/components/admin/PositionsManager.tsx:45-473 (aba Tarefas 267-408); montada em src/pages/AdminPanel.tsx:55,264 | parcial | so_ideia | promo-tarefas (gerador de recorrencia + modelos por cargo, etapas 32 A-32, 33 A-33 e 171 C-08) + Task Gifts camada de pontos (valor por tipo/cargo, etapa 169 C-06) | sql/promo_tarefas_modelo.sql:317-349 (regras_tarefa: titulo_modelo, sla_horas_uteis, checklist_modelo, prioridade; dispara por evento); src/hooks/tasks/recorrencia.ts:13-19 (rotulos Diaria/Semanal/Mensal iguais aos do Task Gifts, sem gerador) |
| I170 | front-ui | regra_de_negocio | Valores padrao do modelo de tarefa (diaria, media, 60 min, 50 XP, 25 moedas, -25 atraso, -50 retrabalho, 24 h) | src/components/admin/PositionsManager.tsx:30-43 | usado | so_ideia | Task Gifts camada de pontos (tabela de bonus/penalidade, etapa 168 C-05) |  |
| I171 | front-ui | regra_de_negocio | Campos do formulario de modelo: frequencia, prioridade low/medium/high/critical, prazo (horas), duracao estimada (min), XP, moedas, penalidade de atraso, penalidade de retrabalho | src/components/admin/PositionsManager.tsx:285-351 e 157-168 (cores e rotulos de prioridade e frequencia) | usado | adaptar | promo-tarefas sql/front (frequencia -> recorrencia; prazo em horas -> sla_horas_uteis; 'critical' -> 'urgent') + Task Gifts camada de pontos (XP e penalidades) | src/hooks/tasks/recorrencia.ts:13-19 (RECURRENCE_LABELS); src/hooks/tasks/workItem.types.ts:9 (Priority low/medium/high/urgent); sql/promo_tarefas_modelo.sql:340 (CHECK de prioridade); src/hooks/tasks/prazoUtil.ts:39 (prazoDoSla) |
| I172 | front-ui | componente_ui | TaskTemplateFormDialog (dialogo separado de modelo de tarefa) | src/components/positions/TaskTemplateFormDialog.tsx:1-82 (importado em src/components/admin/PositionsManager.tsx:21 e nunca renderizado; os testes src/test/acaoDestrutivaConfirma.test.tsx:27 e src/test/cargoDialogoTela.test.tsx:23 so o substituem por um falso) | morto | descartar | nenhum |  |
| I173 | front-ui | componente_ui | Confirmacao ao excluir modelo de tarefa (avisa que tarefas antigas perdem o vinculo) | src/components/admin/PositionsManager.tsx:455-470 (e exclusao de cargo 436-454) | usado | so_ideia | promo-tarefas front (configuracao de regras e modelos, etapa 12 A-12) |  |
| I174 | front-ui | componente_ui | Cadastro de cargo e vinculo pessoa-cargo (PositionFormDialog + AssignmentsTab) | src/components/positions/PositionFormDialog.tsx:1-56; src/components/admin/positions/AssignmentsTab.tsx:27-114; src/services/positionsService.ts:110-278; src/hooks/usePositions.ts:7-65 e 122-158 | usado | descartar | nenhum (cargo vem do Departamento Pessoal V3 via promo-acessos, etapa 8 A-08) | sql/promo_tarefas_modelo.sql:46-106 (tarefas_meu_colaborador_id, tarefas_pode) |
| I175 | front-ui | pagina | Tela 'Regras de penalidade' (atraso, retrabalho, incompleto, qualidade; % e valor fixo de XP e moedas; aumento por reincidencia) | src/components/admin/PenaltyRulesManager.tsx:20-347; montada em src/pages/AdminPanel.tsx:58,265 | parcial | so_ideia | Task Gifts camada de pontos (desconto por dia util de atraso, etapas 166 C-03 e 168 C-05) | sql/promo_tarefas_modelo.sql:717-815 (tarefas_varrer_atrasos: um tarefa.atrasada por dia util); sql/promo_tarefas_modelo.sql:546-561 (tarefas_origem: propria/regra/atribuida); contratos/eventos/tarefa.atrasada/v1.json (dias_uteis_atraso, atraso_horas_uteis, origem) |
| I176 | front-ui | componente_ui | Falhas de acessibilidade e de estados nas telas de penalidade e de cargo | src/components/admin/PenaltyRulesManager.tsx:21 (isLoading lido e nunca usado), 220-243 e 287-290 (chaves sem nome para leitor de tela), 281-284 (mostra so o %, esconde o valor fixo); src/components/admin/PositionsManager.tsx:47 (carregamento tambem ignorado) | usado | descartar | nenhum |  |
| I177 | front-ui | componente_ui | Tabela 'Penalidades recentes' e o servico que a alimenta (getTaskPenalties) | src/components/admin/PenaltyRulesManager.tsx:303-344; src/services/positionsService.ts:341-354; src/hooks/usePositions.ts:197-202 | usado | adaptar | Task Gifts camada de pontos (extrato de pontos por tarefa com contestacao, etapa 175 C-12) | contratos/eventos/tarefa.atrasada/v1.json (sistema_dono, titulo, dia) |
| I178 | front-ui | hook | Hooks do modelo por cargo e das regras de penalidade (usados) | src/hooks/usePositions.ts:68-119 (useTaskTemplates/Create/Update/Delete), 229-265 (usePenaltyRules/Update/Create) | usado | descartar | nenhum | src/hooks/tasks/useMyWorkItems.ts |
| I179 | front-ui | hook | Hooks de pontuacao de tarefa sem tela: useTaskScores, useMyTaskScores, useCompleteTaskScore | src/hooks/usePositions.ts:161-194 | morto | descartar | nenhum | src/hooks/tasks/useMyWorkItems.ts; src/hooks/tasks/workItemMachine.ts |
| I180 | front-ui | componente_ui | Aviso de pontos ao concluir tarefa ('+X XP' / 'penalidade de -X XP') | src/hooks/usePositions.ts:181-189 | morto | so_ideia | Task Gifts camada de pontos (aviso ao creditar o evento) + Zapp 'Minhas tarefas' (etapa 37 A-37) |  |
| I181 | front-ui | hook | Hooks mortos de penalidade manual e de estatistica: useApplyPenalty, useUserTaskStats | src/hooks/usePositions.ts:204-226 e 268-274 | morto | descartar | nenhum |  |
| I182 | front-ui | tipo_ts | Tipos TS de tarefa pontuada, modelo, penalidade e regra (PositionTaskTemplate, TaskScore, TaskPenalty, PenaltyRule) | src/services/positionsService.ts:24-42, 56-78, 80-91, 93-108 | usado | so_ideia | contrato de evento (tarefa.concluida/reaberta/atrasada) + Task Gifts camada de pontos | contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis, origem, prazo); contratos/eventos/tarefa.reaberta/v1.json (status_anterior); src/hooks/tasks/workItem.types.ts:1-46 |
| I183 | front-ui | servico | Servico de modelos de tarefa (cadastrar/editar/apagar em position_task_templates) | src/services/positionsService.ts:173-233 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:317-349 |
| I184 | front-ui | servico | Leitura e criacao de tarefa pontuada (getTaskScores, getMyTaskScores, createTaskScore) | src/services/positionsService.ts:281-323 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:1023-1168 (tarefas_api_atualizar, tarefas_api_listar) |
| I185 | front-ui | servico | Concluir tarefa pontuada (RPC complete_task_score + dano no chefao) | src/services/positionsService.ts:325-338 | morto | so_ideia | Task Gifts camada de pontos (recebedor de tarefa.concluida, etapa 164 C-01) |  |
| I186 | front-ui | servico | Penalidade manual (RPC apply_task_penalty) | src/services/positionsService.ts:356-379 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:717-815 |
| I187 | front-ui | servico | Servico de regras de penalidade (cadastrar e editar em penalty_rules) | src/services/positionsService.ts:382-425 | usado | so_ideia | Task Gifts camada de pontos |  |
| I188 | front-ui | regra_de_negocio | Resumo de tarefas da pessoa (concluida = no prazo ou atrasada; recusada nao conta) | src/services/positionsService.ts:428-458 | morto | adaptar | Task Gifts camada de pontos (cabecalho do extrato, etapa 175 C-12) | src/hooks/tasks/workItemAggregates.ts |
| I189 | front-ui | servico | Integracao Bitrix na pontuacao (createBitrixTaskScore, getBitrixTaskScore) | src/services/positionsService.ts:460-497 | morto | descartar | nenhum | edge/tarefas-inbox |
| I190 | front-ui | pagina | Pagina 'Minhas missoes' (cartao da missao com etapas, barra de progresso, 'Concluir esta etapa' e 'Concluir missao') | src/pages/MinhasMissoes.tsx:19-124 (cartao) e 132-199 (pagina); rota src/App.tsx:310; src/lib/routes.ts:114 | usado | so_ideia | promo-tarefas front (checklist no painel da tarefa, etapa 6 A-06) + Task Gifts camada de pontos (missao que avanca sozinha por tarefas, etapa 172 C-09) | src/components/tasks/exemplo/TarefasExemplo.tsx:124-128 (so o resumo 'Checklist feitos/total'); src/hooks/tasks/checklistObrigatorio.ts:14-58 |
| I191 | front-ui | regra_de_negocio | Progresso de missao autodeclarado pelo colaborador | src/pages/MinhasMissoes.tsx:94-120; src/services/questsService.ts:204-215; src/hooks/useQuests.ts:223-234 | usado | descartar | Task Gifts camada de pontos (passo cumprido por tarefas concluidas, etapa 172 C-09) |  |
| I192 | front-ui | pagina | Construtor de missao (Quest Builder) em 3 etapas com previa ao vivo | src/pages/QuestBuilder.tsx:24-622 (etapas 34-52; validacao com foco no campo 45-59; salvar 297-370; painel 'publicada' 413-450; navegacao por etapas 474-525); rota src/App.tsx:269 | usado | so_ideia | promo-tarefas front (tela de modelos de tarefa ao criar a mao, etapa 33 A-33) + Task Gifts (missao ligada a um conjunto de tarefas, etapa 172 C-09) | src/components/tasks/shared/NewTaskDialog.tsx:1-381 |
| I193 | front-ui | hook | Rascunho local da missao e aviso de 'sair sem salvar' | src/hooks/useDraftAutosave.ts:1-74; src/pages/QuestBuilder.tsx:61-75, 121-152, 235-290, 589-605 | usado | so_ideia | promo-tarefas front | src/components/tasks/shared/new-task/rascunhoDaCaptura.ts:1-39; src/components/tasks/__tests__/NewTaskDialog.descarte.test.tsx |
| I194 | front-ui | componente_ui | Editor de etapas da missao (adicionar, reordenar arrastando, XP por etapa, vazio com chamada) | src/components/quest-builder/QuestStepEditor.tsx:20-180 | usado | adaptar | promo-tarefas front (editor do checklist_modelo das regras e modelos, etapas 12 A-12 e 33 A-33) | src/hooks/tasks/checklistObrigatorio.ts:65-72 (checklistDoModelo, sem tela) |
| I195 | front-ui | componente_ui | Secoes do formulario de missao (Basico, Recompensas e limites, Passos) | src/components/quest-builder/QuestFormSections.tsx:36-109, 110-193, 194-211 | usado | descartar | nenhum | src/components/tasks/shared/new-task/PrazoField.tsx; src/components/tasks/shared/new-task/PrioritySegment.tsx |
| I196 | front-ui | componente_ui | Previa ao vivo da missao | src/components/quest-builder/QuestPreview.tsx:33-179 | usado | descartar | nenhum | src/components/tasks/shared/new-task/TaskPreview.tsx:1-76 |
| I197 | front-ui | componente_ui | Seletor de icone da missao | src/components/quest-builder/IconPicker.tsx:24-74 | usado | descartar | nenhum |  |
| I198 | front-ui | regra_de_negocio | Limites de validacao da missao (titulo 3-100, descricao 10-1000, XP e moedas 0-50.000, prazo 1-365 dias) | src/lib/validations.ts:125-160 | usado | so_ideia | Task Gifts camada de pontos (teto de pontos, etapa 170 C-07) |  |
| I199 | front-ui | componente_ui | Lista de missoes do gestor (filtro por status, esqueleto, vazio, destaque vindo da busca, excluir com confirmacao) | src/components/manager/QuestsList.tsx:16-150; aba em src/pages/ManagerDashboard.tsx:223-306 | usado | descartar | nenhum (missao continua no Task Gifts) |  |
| I200 | front-ui | componente_ui | Cartao de missao do gestor (status, dificuldade, XP, etapas, participantes, menu de acoes) | src/components/manager/QuestCard.tsx:16-27 (configuracoes), 39-152 | usado | descartar | nenhum | src/components/tasks/shared/WorkItemCard.tsx:1-285 |
| I201 | front-ui | componente_ui | Estatistica da missao (atribuidos, concluidos, taxa) | src/components/manager/QuestStatsModal.tsx:21-116; src/services/questsService.ts:309-325 | usado | descartar | nenhum |  |
| I202 | front-ui | componente_ui | Atribuir missao a colaborador (escolher pessoa, ver quem ja participa e em que etapa) | src/components/manager/AtribuirQuestDialog.tsx:30-120; src/services/questsService.ts:181-202 | usado | so_ideia | promo-tarefas front (delegar, observadores e coexecutores, etapa 7 A-07) | src/hooks/tasks/colaboracao.ts:17-46 (delegar); src/components/tasks/shared/ContactCombobox.tsx |
| I203 | front-ui | hook | Hooks de missao (chaves de cache, criacao atomica, edicao que apaga e recria etapas, conclusao com aviso) | src/hooks/useQuests.ts:9-20, 85-133, 135-171, 236-258 | usado | so_ideia | Task Gifts camada de pontos | sql/promo_tarefas_modelo.sql:406-407 (tarefas_chave_idempotencia_uidx) |
| I204 | front-ui | servico | Conclusao de missao com credito unico e efeitos em cascata | src/services/questsService.ts:217-296 | usado | so_ideia | Task Gifts camada de pontos (recebedor de tarefa.concluida, etapas 164 C-01 e 165 C-02) |  |
| I205 | front-ui | servico | Aviso 'nova quest atribuida' e destino do clique | src/services/notificationsService.ts:131-140; src/lib/notificationUrl.ts:38 e 116 | usado | descartar | nenhum | src/hooks/tasks/useWorkItemNotifications.ts |
| I206 | front-ui | servico | Missoes diarias e de departamento por metrica (department_missions, progresso por periodo, resgate) | src/services/missionsService.ts:62-297 (resgate pelo caminho antigo no navegador 189-237); src/hooks/useMissions.ts:14-108 | parcial | so_ideia | Task Gifts camada de pontos (missao de departamento que conta as tarefas do time, etapa 172 C-09) |  |
| I207 | front-ui | componente_ui | Widget 'Missoes do dia' com contagem ate a virada do dia em Sao Paulo | src/components/DailyQuests.tsx:13-251 (contagem 43-50; textos em ingles 136 e 219); montado em src/components/dashboard/DashboardLeftColumn.tsx:58 | parcial | descartar | nenhum | src/lib/localDay.ts |
| I208 | front-ui | componente_ui | Widget 'Missoes do departamento' | src/components/DepartmentMissions.tsx:1-264; montado em src/components/dashboard/DashboardLeftColumn.tsx:61 | parcial | descartar | nenhum |  |
| I209 | front-ui | componente_ui | Estatistica pessoal de missoes (por dificuldade, XP vindo de missoes) | src/pages/PersonalStats.tsx:63-76; src/services/questsService.ts:299-306 | usado | so_ideia | Task Gifts camada de pontos (extrato, etapa 175 C-12) |  |
| I210 | front-ui | componente_ui | Busca global com grupo 'Quests' e atalho 'Criar missao' | src/components/GlobalSearch.tsx:67-117; src/components/search/destinosDaBusca.ts:95 | usado | descartar | nenhum |  |
| I211 | front-ui | regra_de_negocio | Regra 'tarefa no prazo bate no chefao uma vez' (copia de teste do gatilho SQL) | src/lib/bossAutoHooks.ts:122-150; src/lib/bossBattle.ts:17-36 (dano base 10 por tarefa); regra viva no banco: supabase/migrations/20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82-103 | morto | adaptar | Task Gifts camada de pontos (consumir tarefa.concluida com atraso_horas_uteis = 0) | contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis) |
| I212 | front-ui | regra_de_negocio | Regra 'tarefa no prazo da pacote de 3 figurinhas' | src/lib/cardPackTriggers.ts:24-31, 66-91; regra viva no banco: supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:49 (gatilho recriado em 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:28-29); texto em src/lib/cardPackNotifications.ts:36 e src/components/GameNotificationPreferences.tsx:32 | morto | adaptar | Task Gifts camada de pontos |  |
| I213 | front-ui | regra_de_negocio | Regra da Guerra de departamentos: 'tarefa_concluida' (peso 10) e 'tarefa_no_prazo' (peso 5) | src/lib/warAutoHooks.ts:17-26, 153-172; presets em src/components/war/DepartmentWarConfigDialog.tsx:58-60; gatilho supabase/migrations/20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:81-88 (recriado sem correcao em 20261228290000:25-26) | morto | adaptar | Task Gifts camada de pontos |  |
| I214 | front-ui | componente_ui | Cartao 'Tarefa entregue no prazo' nas fontes de dano do chefao | src/components/boss/BossDamageSourcesCard.tsx:10-16 | usado | so_ideia | Task Gifts camada de pontos |  |
| I215 | front-ui | regra_de_negocio | Planejador do chefao assume 1,2 tarefa por pessoa por dia | src/lib/bossBattlePlanner.ts:29-46 (DEFAULT_PACE), 105-116 (conta do dano diario); usado em src/components/boss/BossBattleAdminDialog.tsx:32 | usado | adaptar | Task Gifts camada de pontos (trocar a premissa fixa pela media real de tarefa.concluida por pessoa) |  |
| I216 | front-ui | regra_de_negocio | Indice de alto potencial usa a taxa de entrega no prazo | src/services/highPotentialService.ts:176-182, 227-240, 278-283; usado em src/components/manager/HighPotentialsPanel.tsx e src/services/successionService.ts | parcial | adaptar | Task Gifts camada de pontos (ler os eventos recebidos em vez de task_scores) |  |
| I217 | front-ui | regra_de_negocio | Contador 'missoes concluidas' do perfil soma tarefas | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:323 (complete_task_score: quests_completed + 1 em on_time/late); lido em src/services/highPotentialService.ts:279 | parcial | descartar | Task Gifts camada de pontos (contador proprio de tarefas vindo dos eventos) |  |
| I218 | front-ui | regra_de_negocio | Bingo com casas 'Concluir N tarefas', 'N tarefas no prazo' e 'N sem retrabalho' | supabase/migrations/20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:115-127 e 435-440; supabase/migrations/20260806232000_bingo_rpcs_only.sql:18-30; no front so src/lib/bingoEngine.ts:15-20 (campos da casa) e src/services/bingoService.ts:19 ('insufficient_tasks') | parcial | adaptar | Task Gifts camada de pontos |  |
| I219 | front-ui | componente_ui | Textos e origens que prometem premio por tarefa concluida (figurinha, raspadinha, chefao, guerra) | src/components/cards/PackList.tsx:10,46; src/pages/ScratchCardPage.tsx:24,80,104; src/pages/BossBattlePage.tsx:57,254; src/components/war/WarLiveFeed.tsx:71; src/pages/DepartmentWarPage.tsx:432; src/services/scratchCardService.ts:6; src/services/tradingCardsService.ts:6 | usado | so_ideia | Task Gifts camada de pontos (revisar textos quando os eventos chegarem) |  |
| I220 | front-ui | componente_ui | Webhooks de saida oferecem os eventos 'task.completed' e 'task.overdue' | src/pages/WebhookSubscriptionNew.tsx:18-27; src/components/webhooks/EditWebhookDialog.tsx:15-24; rota src/App.tsx:343 | parcial | descartar | contrato de evento (tarefa.concluida/tarefa.atrasada sao publicados pelo promo-tarefas; o Task Gifts nao reemite) | contratos/eventos/tarefa.concluida/v2.json; contratos/eventos/tarefa.atrasada/v1.json; edge/eventos-despachante |
| I221 | front-ui | componente_ui | Toasts de jogo (XP, moedas, missao) do GamificationContext | src/components/ui/gamified-toast.tsx:11, 64, 278-290; src/contexts/GamificationContext.tsx:27-96 (provedor montado em src/components/Providers.tsx:122) | morto | descartar | nenhum |  |
| I222 | front-ui | componente_ui | MicroQuestCard / MicroQuestsList (cartao com cronometro de execucao) | src/components/ui/micro-quest-card.tsx:12-269 (cronometro acelerado 'para demo' 53; textos 'INITIATE_TASK' 167 e 'HOT_TASKS' 250) | morto | descartar | nenhum |  |
| I223 | front-ui | componente_ui | Passo do tour de boas-vindas 'Micro quests: tarefas rapidas de 2-5 minutos' | src/components/onboarding/tours/dashboardTour.ts:32-38 (aponta para data-tour='micro-quests', que so existe em src/components/ui/micro-quest-card.tsx:242) | parcial | descartar | nenhum |  |
| I224 | front-ui | componente_ui | QuestListSkeleton (esqueleto da lista de missoes) | src/components/ui/loading-state.tsx:199-221 | morto | descartar | nenhum | src/components/tasks/shared/WorkItemCardSkeleton.tsx:1-5; src/components/tasks/shared/BoardColumnSkeleton.tsx:7-13 |
| I225 | front-ui | componente_ui | EmptyState padrao (sem dados / sem resultado / erro, com acao principal e secundaria) | src/components/ui/empty-state.tsx:9-140 | usado | descartar | nenhum | src/components/tasks/TasksEmptyState.tsx:13-50 |
| I226 | front-ui | servico | Ações de PDI com prazo e alerta de 'PDI vencido' | src/services/pdiService.ts:111-126 (getOverdueActions); src/services/developmentPlanService.ts:107-200; src/hooks/usePDIAlerts.ts:116-141; src/components/admin/PDIAlertsPanel.tsx:33,157 (montado em src/pages/AdminPanel.tsx:70 e src/pages/ManagerDashboard.tsx:25); src/services/oneOnOnePreparationService.ts:156, 231-347 | usado | so_ideia | promo-tarefas (acao de PDI vira tarefa no sistema dono do PDI, com prazo e chefe) - decisao pendente | sql/promo_tarefas_modelo.sql:717-815 (atraso por dia util) |
| I227 | front-ui | componente_ui | Itens de acao do check-in 1:1 (lista com marcar feito) | src/services/checkinsService.ts:155-190 (addActionItem, toggleActionItem); src/pages/Checkins.tsx:89-92, 201-202; src/components/checkins/CheckinCard.tsx:66-70; rota src/App.tsx:316 | usado | so_ideia | promo-tarefas (acao do 1:1 vira tarefa atribuida com prazo) - decisao pendente | src/hooks/tasks/checklistObrigatorio.ts |
| I228 | front-ui | pagina | Planos de acao 5W2H do clima (itens com status, prioridade e prazo) | src/pages/ActionPlans.tsx:1-188; src/components/engagement/plans/ActionPlanItemList.tsx:22-27, 108-112; src/services/actionPlansService.ts:5-40; src/hooks/useActionPlans.ts; rota src/App.tsx:314 | usado | so_ideia | promo-tarefas (item do plano vira tarefa do time responsavel) - decisao pendente | src/hooks/tasks/workItem.types.ts:9 |
| I229 | front-ui | servico | Acoes de postmortem (responsavel, prioridade, prazo, atrasadas) | src/services/postmortemActionsService.ts:14-37; src/pages/Postmortems.tsx:334-346, 755-811; RPC check_overdue_postmortem_actions; rota src/App.tsx:340 | usado | so_ideia | promo-tarefas (acao de postmortem vira tarefa do time de TI) - decisao pendente | sql/promo_tarefas_modelo.sql:317-349 |
| I230 | front-ui | componente_ui | Pedido de feedback 360 com prazo | src/components/feedback/FeedbackRequestForm.tsx:53, 136, 242-246 | usado | so_ideia | promo-tarefas (pedido de feedback vira tarefa para quem deve responder) - decisao pendente |  |
| I231 | front-ui | design | Design system: cores com tokens HSL (primaria laranja, secundaria azul) e tokens de jogo xp/coins/streak | DESIGN_SYSTEM_REPORT.md:90-172 e 348-359; PADROES_LAYOUT_UX.md:97-343 | usado | so_ideia | Task Gifts camada de pontos (extrato) e doc | README.md:50 (contrato do hospedeiro: shadcn + CSS de tokens) |
| I232 | front-ui | design | Animacoes de gamificacao (brilho da barra de XP, fogo da sequencia, moeda girando, flash de nivel) | PADROES_LAYOUT_UX.md:632-708 | usado | descartar | nenhum | src/lib/motion.ts:1-30 |
| I233 | front-ui | design | Acessibilidade e foco do design system (reducao de movimento, anel de foco) | PADROES_LAYOUT_UX.md:967-1002 e 1141-1156 | usado | so_ideia | doc | src/components/tasks/__tests__/movimentoEContraste.test.tsx |
| I234 | front-ui | doc | Padrao de 3 camadas (servico -> hook React Query -> componente) | PADROES_LAYOUT_UX.md:1422-1511 | so_doc | descartar | nenhum | src/adapter.ts; src/hooks/tasks/useMyWorkItems.ts |
| I235 | front-ui | doc | Historias do Storybook 'Gamification/Quests' (missao ativa, concluida, bloqueada, lista, missoes diarias) | src/stories/gamification/Quests.stories.tsx:12-327 | so_doc | descartar | nenhum |  |
| I236 | front-ui | teste | Testes do servico de modelos, pontuacao e penalidades | src/test/positionsService.test.ts:103-140 (modelos), 194-233 (pontuacoes de tarefa), 234-289 (penalidades e regras), 290-344 (resumo: recusada nao conta, nulo vale zero) | usado | so_ideia | Task Gifts camada de pontos (testes do extrato e do credito) |  |
| I237 | front-ui | teste | Testes de tela de cargo (abrir formulario, salvar, confirmar exclusao com contagem de ocupantes) | src/test/cargoDialogoTela.test.tsx:34-54; src/test/acaoDestrutivaConfirma.test.tsx:38-61 | usado | descartar | nenhum |  |
| I238 | front-ui | teste | Testes de 'Minhas missoes' e de atribuicao | src/test/minhasMissoes.test.tsx:60-93; src/test/atribuirQuest.test.tsx:43-55 | usado | so_ideia | promo-tarefas front (testes do checklist no painel, etapa 6 A-06) | src/hooks/tasks/__tests__/checklistObrigatorio.test.ts |
| I239 | front-ui | teste | Testes do Quest Builder (edicao, etapas, descarte, rascunho, criacao atomica) | src/test/questBuilderEdicao.test.tsx:93-210; src/test/questBuilderEtapas157.test.tsx:77-136; src/test/questBuilderDescarte.test.tsx:75-151; src/test/questBuilderRascunho149.test.tsx:44-119; src/test/questCriaAtomica164.test.tsx:47-95 | usado | so_ideia | promo-tarefas front (tela de modelos, etapa 33 A-33) | src/components/tasks/__tests__/NewTaskDialog.descarte.test.tsx |
| I240 | front-ui | teste | Testes dos servicos de missao, resgate e busca | src/test/questsService.test.ts:61-150; src/test/missionsService.test.ts:61-371; src/test/missionClaimRpc.test.ts:37-67; src/test/buscaGlobalQuestDestacada.test.tsx:41-62; src/test/sequenciaDasMissoesDiarias.test.tsx:26-65 | usado | so_ideia | Task Gifts camada de pontos |  |
| I241 | front-ui | teste | Testes de simulacao dos consumidores de tarefa (chefao, figurinhas, guerra) | src/test/bossAutoHooks.simulation.test.ts:88-110; src/test/cardPackTriggers.simulation.test.ts:20-61; src/test/warAutoHooks.simulation.test.ts:166-212 | usado | adaptar | Task Gifts camada de pontos (testes do recebedor de tarefa.concluida/reaberta) |  |
| I242 | regras-docs | tabela | Tabela task_scores (ficha de pontos de cada tarefa) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:49-81 | parcial | so_ideia | Task Gifts camada de pontos (extrato por tarefa, etapa 175) | sql/promo_tarefas_modelo.sql:356-404 (tabela tarefas: a tarefa em si, com prazo, status, concluida_em) |
| I243 | regras-docs | tipo_ts | Situações da tarefa: pendente, no prazo, atrasada, rejeitada, retrabalho | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:3; src/integrations/supabase/types.ts:13245-13250 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:368-369 (6 status: backlog, todo, doing, waiting, done, cancelled) |
| I244 | regras-docs | tabela | Tabela task_penalties (histórico de penalidades) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:83-94; CHECK 20261256000000_fecha_forjas_criticas_da_economia.sql:15-27 | parcial | adaptar | Task Gifts camada de pontos (lançamento de débito no extrato, etapas 166 e 175) |  |
| I245 | regras-docs | tabela | Tabela penalty_rules (regras de penalidade configuráveis) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:96-117 | parcial | adaptar | Task Gifts camada de pontos (tabela de bônus e penalidade, etapa 168) |  |
| I246 | regras-docs | regra_de_negocio | Regra: atraso leve, moderado e grave descontam 25%, 50% e 75% do XP | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:321-323 | so_doc | adaptar | Task Gifts camada de pontos (etapa 168, valores decididos pelo dono) | sql/promo_tarefas_modelo.sql:609-629 (tarefa.concluida v2 leva atraso_horas_uteis medido contra o prazo anterior) |
| I247 | regras-docs | regra_de_negocio | Regra: 1º retrabalho tira 50%, retrabalho repetido tira 100% | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:324-325 | so_doc | so_ideia | Task Gifts camada de pontos, só depois de existir revisão no promo-tarefas (etapa 26) |  |
| I248 | regras-docs | regra_de_negocio | Regra: tarefa incompleta no prazo perde 100% | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:326 | so_doc | so_ideia | Task Gifts camada de pontos (desconto por dia útil de atraso, etapa 166) | sql/promo_tarefas_modelo.sql:717-796 (tarefas_varrer_atrasos publica tarefa.atrasada 1x por dia útil); contratos/registro.json:340-351 |
| I249 | regras-docs | regra_de_negocio | Regra: reincidência multiplica a penalidade por 1,5 | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:110-112 | so_doc | so_ideia | Task Gifts camada de pontos (etapas 168 e 170) |  |
| I250 | regras-docs | tabela | Tabela position_task_templates (rotina de tarefas por cargo) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:17-35 | parcial | so_ideia | promo-tarefas sql (regra de agenda por cargo + recorrência; cargo vindo do DP V3), etapa 171 | sql/promo_tarefas_modelo.sql:317-349 (regras_tarefa: titulo_modelo, checklist_modelo, sla_horas_uteis); src/hooks/tasks/recorrencia.ts:42-92 (proximoPrazoRecorrente/proximaOcorrencia: recorrência pura, sem gerador agendado) |
| I251 | regras-docs | tabela | Tabelas positions e user_positions (cargo e vínculo pessoa-cargo) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:5-15, 37-47 | parcial | descartar | nenhum para tarefas (cargo é do DP V3) | sql/promo_tarefas_modelo.sql:24-33 (acesso_usuario espelha colaborador do DP V3) |
| I252 | regras-docs | funcao_sql | Função complete_task_score (concluir tarefa e calcular pontos) | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:217-348 (versões anteriores: 20251223002456:201-317; 20260728183016:1-130) | morto | adaptar | Task Gifts camada de pontos, reescrita como consumidor de tarefa.concluida/cancelada/reaberta (etapas 164-167) | sql/promo_tarefas_modelo.sql:563-634 (tarefas_publicar_ponte publica o fato; não decide pontos) |
| I253 | regras-docs | regra_de_negocio | Regra: tarefa no prazo ganha o XP e as moedas do modelo (padrão 50 XP e 25 moedas) | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-277, 294-297 | morto | adaptar | Task Gifts camada de pontos (etapas 165 e 169: valor por tipo de tarefa, cargo e prazo) |  |
| I254 | regras-docs | regra_de_negocio | Regra: atrasada ganha XP menos o desconto de atraso e metade das moedas (padrão 25 XP e 10 moedas) | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:278-281, 298-301 | morto | adaptar | Task Gifts camada de pontos (etapa 166) | sql/promo_tarefas_modelo.sql:609-629 (atraso_horas_uteis no evento) |
| I255 | regras-docs | regra_de_negocio | Regra antifraude: quem declara 'no prazo' depois do prazo vira 'atrasada' | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:267-271 | morto | so_ideia | Task Gifts camada de pontos (o atraso é medido pelo servidor do dono da tarefa, etapa 167) | sql/promo_tarefas_modelo.sql:609-629 (o atraso é calculado pelo banco, ninguém declara); :498-505 e :107-127 (trava de prazo 0.15.1) |
| I256 | regras-docs | regra_de_negocio | Regra de permissão: colaborador só conclui a própria e só como no prazo/atrasada; gestor rejeita ou devolve | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-256 | morto | so_ideia | promo-tarefas sql (aprovação/revisão de tarefa, etapa 26); Task Gifts só pontua o resultado | sql/promo_tarefas_modelo.sql:65-99 (tarefas_pode: responsável, criador, chefe imediato) |
| I257 | regras-docs | regra_de_negocio | Falha: gestor pode concluir de novo uma tarefa já fechada e creditar duas vezes | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:240-255, 307-325 | morto | descartar | Task Gifts camada de pontos (lição: crédito único por chave do evento) | sql/promo_tarefas_modelo.sql:597 (chave tarefa:{id}:v{versao}) |
| I258 | regras-docs | regra_de_negocio | Regra: retrabalho tira o desconto de retrabalho; rejeitada perde todo o XP possível | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:282-289, 302-304, 316 | morto | so_ideia | Task Gifts camada de pontos, depois da revisão existir no promo-tarefas (etapa 26) |  |
| I259 | regras-docs | regra_de_negocio | Regra: XP do perfil nunca fica negativo | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:319-325; 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:183-189 (apply_task_penalty) | morto | adaptar | Task Gifts camada de pontos |  |
| I260 | regras-docs | regra_de_negocio | Regra: conclusão de tarefa soma no contador 'quests_completed' do perfil | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:323 | morto | descartar | nenhum |  |
| I261 | regras-docs | regra_de_negocio | Regra: atraso medido em horas corridas | supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:262-265 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:244-290 (tarefas_horas_uteis_entre: 08-18h, seg-sex, sem feriado) |
| I262 | regras-docs | funcao_sql | Função apply_task_penalty (penalidade manual) | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:161-199; restrita em 20260711192623_7a46baef-8f78-4c1d-a09f-c03ede842682.sql:28,52 e 20260711194518_21fe4b98-2203-4c4c-9e6e-473619271142.sql:9; reforçada em 20261256000000_fecha_forjas_criticas_da_economia.sql:9-13 | morto | so_ideia | Task Gifts camada de pontos (ajuste manual auditado, etapa 175 contestação) |  |
| I263 | regras-docs | regra_de_negocio | Trava: penalidade só pelo servidor e nunca negativa | supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:9-27; 20260711194518_21fe4b98-2203-4c4c-9e6e-473619271142.sql:9 | usado | copiar | Task Gifts camada de pontos |  |
| I264 | regras-docs | rls | Permissões de task_scores: gestor/admin insere, altera e apaga qualquer linha direto | supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1279-1283 (histórico: 20260306000302_813b5413-999e-4aa0-b775-d8bfb6ac9340.sql:1-14 trocou 'qualquer um' por gestor/admin) | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:1104-1221 (RLS por colunas de trabalho, sem DELETE) |
| I265 | regras-docs | rls | Permissões de modelos, regras e penalidades | supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1161-1162, 1169-1170, 1276-1278 | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:1126-1128 (config só leitura para o app; escrita por service_role/TI) |
| I266 | regras-docs | migration | Índices e gatilhos de updated_at de tarefa | supabase/migrations/20261228230000_reaproveita_indices_de_producao.sql:120, 152-156; 20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:155-158 | parcial | descartar | nenhum | sql/promo_tarefas_modelo.sql:406-411 |
| I267 | regras-docs | servico | Colunas Bitrix24 em task_scores e funções createBitrixTaskScore/getBitrixTaskScore | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:54, 58, 76-77; src/services/positionsService.ts:461-497 | morto | descartar | nenhum (limpeza RB-207) | edge/tarefas-inbox/index.ts:1-22 (entrada assinada de evento) |
| I268 | regras-docs | tabela | Tabela external_tasks (tarefas recebidas de sistemas externos) | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:66-90; RLS 20261228140000_congela_rls_e_grants_producao.sql:955-956 | morto | descartar | nenhum (limpeza RB-207) | sql/promo_tarefas_modelo.sql:471-479 (tarefa_inbox: evento recebido uma vez) |
| I269 | regras-docs | funcao_sql | Função process_external_task (liga tarefa externa à pessoa pelo e-mail) | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:174-227 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:596 (eventos tarefa.* levam dp_colaborador_id) |
| I270 | regras-docs | funcao_sql | Função complete_external_task (pontua tarefa externa pelo status que o remetente manda) | supabase/migrations/20251223004907_a86e0107-2f15-44d6-a578-ac74fe6e8679.sql:229-327 | morto | descartar | nenhum | sql/promo_tarefas_modelo.sql:609-629 |
| I271 | regras-docs | pagina | Tela /admin/api-keys (chaves para entrada de tarefa externa) | src/App.tsx:329; src/pages/ApiKeysAdmin.tsx | parcial | descartar | nenhum (limpeza RB-207) | edge/_shared/promo-tarefas/http.ts:22-50 (assinatura HMAC, falha fechada) |
| I272 | regras-docs | componente_ui | Eventos de saída task.completed e task.overdue no cadastro de webhook | src/pages/WebhookSubscriptionNew.tsx:18-27; src/components/webhooks/EditWebhookDialog.tsx:16-17 | so_doc | descartar | nenhum | contratos/registro.json:340-351, 394-405 (tarefa.atrasada v1 e tarefa.concluida v2 produzidos pelo promo-tarefas) |
| I273 | regras-docs | servico | positionsService (serviço de cargos, modelos, fichas e penalidades) | src/services/positionsService.ts:110-458 | parcial | descartar | nenhum |  |
| I274 | regras-docs | servico | Estatística de tarefas por pessoa (getUserTaskStats) | src/services/positionsService.ts:428-458 | morto | so_ideia | Task Gifts camada de pontos (extrato por tarefa, etapa 175) | src/components/tasks/shared/TasksKpiStrip.tsx:318-447 (KPIs pessoais de tarefa) |
| I275 | regras-docs | tipo_ts | Tipos TaskScore, TaskPenalty, PenaltyRule, PositionTaskTemplate | src/services/positionsService.ts:12-108 | parcial | descartar | nenhum | src/adapter.ts:7-67 |
| I276 | regras-docs | hook | Hooks de tarefa em usePositions | src/hooks/usePositions.ts:161-227, 268-274 | morto | descartar | nenhum | src/hooks/tasks/useMyWorkItems.ts:1-31 |
| I277 | regras-docs | hook | Hooks de cargos e modelos em usePositions | src/hooks/usePositions.ts:7-160, 229-266 | usado | descartar | nenhum |  |
| I278 | regras-docs | componente_ui | Tela 'Tarefas por cargo' (aba do PositionsManager) | src/components/admin/PositionsManager.tsx:30-43, 97-117, 196-199, 270-404; montada em src/pages/AdminPanel.tsx:264 | usado | so_ideia | promo-tarefas front (configuração de regra de agenda por cargo, etapas 12 e 171) |  |
| I279 | regras-docs | componente_ui | TaskTemplateFormDialog | src/components/positions/TaskTemplateFormDialog.tsx:1-82 | morto | descartar | nenhum |  |
| I280 | regras-docs | componente_ui | Tela de regras de penalidade (PenaltyRulesManager) | src/components/admin/PenaltyRulesManager.tsx:20-345; montada em src/pages/AdminPanel.tsx:265 | usado | so_ideia | Task Gifts front (tela da tabela de bônus e penalidade, etapa 168) |  |
| I281 | regras-docs | gatilho | Gancho: tarefa no prazo e sem retrabalho dá pacote de 3 cartas | supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:35-57 (chave única 'pack:task:<id>' em :22-27); 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:28-29; espelho src/lib/cardPackTriggers.ts:68-92 | parcial | adaptar | Task Gifts camada de pontos (consumidor de tarefa.concluida v2 com atraso 0) |  |
| I282 | regras-docs | gatilho | Gancho: tarefa no prazo dá 10 de dano no chefão do departamento | supabase/migrations/20260728131056_e5e1de7c-be59-4331-a29c-61de27488ac2.sql:82-104; valor base 20260728125833_b6b2c15a-1960-4e13-9c2a-0cdff052ea01.sql:11; espelho src/lib/bossAutoHooks.ts:124-150 e src/lib/bossBattle.ts:18 | parcial | adaptar | Task Gifts camada de pontos (consumidor de tarefa.concluida v2) |  |
| I283 | regras-docs | regra_de_negocio | Falha: dano no chefão 'por tarefa' pode ser forjado e duplicado | supabase/migrations/20260728125833_b6b2c15a-1960-4e13-9c2a-0cdff052ea01.sql:121-150, 188-189; src/services/positionsService.ts:330-336; src/services/bossBattleService.ts:128-134 | usado | descartar | Task Gifts camada de pontos (lição antifraude: dano/ponto por tarefa só a partir do evento no servidor) |  |
| I284 | regras-docs | gatilho | Gancho: tarefa concluída e no prazo conta na guerra entre departamentos | supabase/migrations/20260727231914_e85bd74f-7295-4e96-8574-5961a889ed41.sql:73-101; 20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-26; espelho src/lib/warAutoHooks.ts:70-71, 153-170 | morto | adaptar | Task Gifts camada de pontos (consumidor de tarefa.concluida v2) |  |
| I285 | regras-docs | funcao_sql | Bingo: casas 'tarefas concluídas', 'no prazo' e 'sem retrabalho' | supabase/migrations/20260806232000_bingo_rpcs_only.sql:18-29 (versão original 20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:115-127) | morto | adaptar | Task Gifts camada de pontos (contar a partir do extrato de tarefas) |  |
| I286 | regras-docs | migration | Ranking: coluna 'tarefas concluídas' no cache do ranking | supabase/migrations/20261228120000_cron_jobs_e_leaderboard_cache.sql:47, 57-60; atualização a cada 5 min em :161; leitura fechada em :78 | parcial | adaptar | Task Gifts camada de pontos (ranking por tarefa lendo o extrato) |  |
| I287 | regras-docs | regra_de_negocio | Potencial (HiPo): taxa de entrega no prazo pesa até 30 pontos do fator desempenho | src/services/highPotentialService.ts:176-182, 227-241, 278-283; tela src/components/manager/HighPotentialsPanel.tsx | usado | adaptar | Task Gifts camada de pontos (ler % no prazo dos eventos de tarefa) |  |
| I288 | regras-docs | tabela | Extrato economy_grants (crédito único por fato, valor decidido no servidor) | supabase/migrations/20261230000000_economia_valor_no_servidor.sql:10-26, 42-63 | usado | so_ideia | Task Gifts camada de pontos (novo tipo 'tarefa' com a chave do evento) | sql/promo_tarefas_modelo.sql:597 (chave tarefa:{id}:v{versao}) |
| I289 | regras-docs | tabela | Missões com etapas: tabelas custom_quests, quest_steps, quest_assignments | supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:1-47; RLS 20261228140000_congela_rls_e_grants_producao.sql:875-878, 1209-1216 | usado | descartar | Task Gifts fica como jogo; no futuro missão vira conjunto de tarefas do promo-tarefas (etapa 172) | sql/promo_tarefas_modelo.sql:356-404, 425-434 (tarefa + checklist) |
| I290 | regras-docs | funcao_sql | Função complete_quest_assignment (concluir missão e creditar uma vez) | supabase/migrations/20261230000000_economia_valor_no_servidor.sql:372-408; valor em 20261245010000_fatos_da_economia_no_servidor.sql:78-84 | usado | so_ideia | Task Gifts camada de pontos (mesmo padrão para tarefa) |  |
| I291 | regras-docs | regra_de_negocio | Regra: missão anda etapa por etapa, em ordem, e só conclui na última | src/pages/MinhasMissoes.tsx:24-28, 94-119 | usado | so_ideia | promo-tarefas sql e front (opção 'checklist sequencial') | sql/promo_tarefas_modelo.sql:425-434 (tarefa_checklist com posicao); src/hooks/tasks/checklistObrigatorio.ts:1-72 |
| I292 | regras-docs | regra_de_negocio | Falha: concluir missão não confere se as etapas foram feitas | supabase/migrations/20261230000000_economia_valor_no_servidor.sql:386-391 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:673-697 (tarefas_conferir_checklist: item obrigatório pendente impede concluir) |
| I293 | regras-docs | rls | Falha: a pessoa pode alterar qualquer coluna da própria atribuição de missão | supabase/migrations/20261228140000_congela_rls_e_grants_producao.sql:1211; src/services/questsService.ts:204-215 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:1163-1166 (UPDATE só em colunas de trabalho) |
| I294 | regras-docs | regra_de_negocio | Falha: XP por etapa aparece na tela e nunca é pago | src/components/quest-builder/QuestStepEditor.tsx:8-13, 21-28, 116-130; supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:34; 20261245010000_fatos_da_economia_no_servidor.sql:78-84 | morto | descartar | nenhum |  |
| I295 | regras-docs | regra_de_negocio | Regra: prazo em dias e máximo de participantes da missão | supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:19-20; src/lib/validations.ts:140-150; src/components/manager/QuestStatsModal.tsx:100-106 | so_doc | descartar | nenhum | sql/promo_tarefas_modelo.sql:373-374 (prazo e SLA reais) |
| I296 | regras-docs | hook | Edição de missão apaga e regrava as etapas sem transação | src/hooks/useQuests.ts:135-170 (apaga/cria em :149-160) | usado | descartar | nenhum |  |
| I297 | regras-docs | hook | Criação de missão com desfazer se as etapas falharem | src/hooks/useQuests.ts:85-133 | usado | so_ideia | promo-tarefas front (criar tarefa com checklist) | sql/promo_tarefas_modelo.sql:395, 406-407 (chave_idempotencia); src/adapter.ts:66 (client_task_id) |
| I298 | regras-docs | componente_ui | Atribuição de missão sem repetir a mesma pessoa | src/components/manager/AtribuirQuestDialog.tsx:36-37; sem UNIQUE em supabase/migrations/20251212195545_7f624875-5a3e-4a74-a814-2bfd3f005b69.sql:39-46 | usado | descartar | nenhum | sql/promo_tarefas_modelo.sql:981 (trava por chave) |
| I299 | regras-docs | servico | Aviso de missão atribuída e de missão concluída | src/services/questsService.ts:191-199, 262-275; src/services/notificationsService.ts:131 | usado | so_ideia | Zapp (central de avisos, DD-80): 'tarefa atribuída a você' (a partir de tarefa.criada) e 'você ganhou X pontos pela tarefa' | src/hooks/tasks/useWorkItemNotifications.ts:1-27 (só alarme de lembrete); contratos/registro.json:407 (tarefa.criada existe) |
| I300 | regras-docs | regra_de_negocio | Missão concluída alimenta missão de departamento 'quest_completed' | src/services/questsService.ts:277-282; src/services/missionsService.ts:275-290 | usado | so_ideia | Task Gifts camada de pontos (indicador 'tarefa_concluida' alimentado pelo evento, etapa 172) |  |
| I301 | regras-docs | funcao_sql | Falha: avanço de missão de departamento sem fato e com incremento livre | supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:632-690 (guarda de colega em :595 e :661); chamado do navegador em src/services/missionsService.ts:275-290 | usado | descartar | Task Gifts camada de pontos (lição: indicador de tarefa só avança no consumidor do evento, no servidor) |  |
| I302 | regras-docs | componente_ui | Editor de etapas com arrastar para reordenar (QuestStepEditor) | src/components/quest-builder/QuestStepEditor.tsx:1-180 | usado | adaptar | promo-tarefas front (checklist no painel da tarefa, etapa 6; lacuna L21) | src/hooks/tasks/checklistObrigatorio.ts:1-72 (lógica pura, sem tela) |
| I303 | regras-docs | pagina | Construtor de missão em 3 passos (QuestBuilder) | src/pages/QuestBuilder.tsx:32-62, 212-240, 310-367; rota src/App.tsx:269 | usado | so_ideia | promo-tarefas front (configurar regra/rotina pela tela, etapa 12) |  |
| I304 | regras-docs | hook | Rascunho local com validade de 7 dias (useDraftAutosave) | src/hooks/useDraftAutosave.ts:1-74 | usado | adaptar | promo-tarefas front (só a validade e a versão do rascunho) | src/components/tasks/shared/NewTaskDialog.tsx:36-40, 106-124 (rascunhoDaCaptura); src/components/tasks/shared/WorkItemSheet.tsx:257-270 (aviso de alteração não salva) |
| I305 | regras-docs | pagina | Tela Minhas Missões | src/pages/MinhasMissoes.tsx:1-199; rota src/App.tsx:310 | usado | descartar | nenhum | src/components/tasks/TasksModule.tsx (lista/quadro/agenda das minhas tarefas) |
| I306 | regras-docs | componente_ui | Lista de missões do gestor, atribuição e estatísticas | src/components/manager/QuestsList.tsx:1-150; src/components/manager/AtribuirQuestDialog.tsx:1-120; src/components/manager/QuestStatsModal.tsx:1-116 | usado | so_ideia | promo-tarefas front (relatório por time, lacuna L14) |  |
| I307 | regras-docs | servico | questsService e useQuests | src/services/questsService.ts:31-326; src/hooks/useQuests.ts:1-259 | usado | descartar | nenhum |  |
| I308 | regras-docs | regra_de_negocio | Curto-circuito 'missão já creditada' no front | src/services/questsService.ts:217-240 | usado | so_ideia | Task Gifts camada de pontos (efeitos só na primeira vez, de preferência no servidor) |  |
| I309 | regras-docs | gatilho | Aviso automático 'você ganhou N cartas por entregar sua tarefa no prazo' | supabase/migrations/20260728123409_4e17cc5d-17dd-48c2-9a38-0cfd300ab2ad.sql:1-25 (texto em :13); preferência em src/components/GameNotificationPreferences.tsx:32 | parcial | so_ideia | Zapp (central de avisos, DD-80) com texto do Task Gifts ao pontuar tarefa |  |
| I310 | regras-docs | regra_de_negocio | Raspadinha com origem 'tarefa concluída' | supabase/migrations/20260727221231_aacc3a8b-99f9-4836-85f0-f639d99184f1.sql:27; 20261256000000_fecha_forjas_criticas_da_economia.sql:236-253; src/pages/ScratchCardPage.tsx:24, 80, 104; src/services/scratchCardService.ts:6 | morto | so_ideia | Task Gifts camada de pontos (prêmio por tarefa.concluida, se o dono quiser) |  |
| I311 | regras-docs | componente_ui | Pesos sugeridos da guerra: tarefa concluída 10 pontos, no prazo 5 | src/components/war/DepartmentWarConfigDialog.tsx:57-65; usado em src/pages/DepartmentWarPage.tsx | usado | adaptar | Task Gifts camada de pontos (guerra alimentada por tarefa.concluida v2) |  |
| I312 | regras-docs | dado | Cartela de bingo semeada com 6 casas de tarefa | supabase/migrations/20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:423-445 (casas de tarefa em :435-440) | parcial | so_ideia | Task Gifts camada de pontos (metas do bingo lendo o extrato de tarefas) |  |
| I313 | regras-docs | componente_ui | Textos de tela que prometem recompensa por tarefa concluída | src/components/boss/BossDamageSourcesCard.tsx:10-16; src/pages/BossBattlePage.tsx:57, 254; src/components/cards/PackList.tsx:10, 46; src/pages/DepartmentWarPage.tsx:432; src/components/war/WarLiveFeed.tsx:71; src/pages/BingoPage.tsx:140; src/pages/ScratchCardPage.tsx:80, 104 | usado | adaptar | Task Gifts front (textos passam a ser verdade quando o consumidor de tarefa.concluida ligar) |  |
| I314 | regras-docs | teste | Testes do serviço de cargos/tarefas (positionsService.test) | src/test/positionsService.test.ts:1-344 (33 casos) | usado | descartar | nenhum | edge/testes/*.ts (Postgres descartável) |
| I315 | regras-docs | teste | Testes de missão (serviço, crédito único, tela, construtor) | src/test/questsService.test.ts (14); src/test/questCreditadaUmaVez.test.ts (2); src/test/minhasMissoes.test.tsx (2); src/test/atribuirQuest.test.tsx (1); src/test/questBuilderDescarte.test.tsx (6); questBuilderEdicao.test.tsx (8); questBuilderEtapas157.test.tsx (5); questBuilderRascunho149.test.tsx (4); questCriaAtomica164.test.tsx (3); validacaoQuestBuilderForm.test.ts (5) | usado | so_ideia | Task Gifts camada de pontos (caso de teste 'evento repetido não credita de novo') | edge/testes/idempotencia.test.ts |
| I316 | regras-docs | teste | Testes dos ganchos de jogo por tarefa (cartas, chefão, guerra) | src/test/cardPackTriggers.simulation.test.ts (16); src/test/bossAutoHooks.simulation.test.ts (12); src/test/warAutoHooks.simulation.test.ts (13) | usado | so_ideia | Task Gifts camada de pontos (casos de borda do consumidor de tarefa.concluida) |  |
| I317 | regras-docs | teste | Testes da taxa de entrega no prazo do potencial | src/test/highPotentialService.test.ts:155-173 (2 casos) | usado | adaptar | Task Gifts camada de pontos (casos de teste do potencial lendo o extrato) |  |
| I318 | regras-docs | teste | Teste SQL real das travas de penalidade | scripts/db-tests/forjas-criticas.sql:8, 26-35, 76-111; scripts/db-tests/esquema-forjas-criticas.sql:29-50 | usado | adaptar | Task Gifts camada de pontos (modelo de teste SQL do consumidor) | edge/testes/ponte.test.ts (Postgres descartável) |
| I319 | regras-docs | teste | Testes da tela de cargos e modelos | src/test/cargoDialogoTela.test.tsx (2); src/test/acaoDestrutivaConfirma.test.tsx (2) | usado | descartar | nenhum |  |
| I320 | regras-docs | dado | Dado: 6 regras de penalidade semeadas; 0 fichas, 0 modelos, 0 cargos, 0 tarefas externas, 0 atribuições de missão | supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:319-326; contagens no relatório do banco (RELATORIO-BANCO-TASK-GIFTS-COMPLETO.md:58, 251) e docs/prod-readiness.md:126 | parcial | so_ideia | Task Gifts camada de pontos (ponto de partida para o dono decidir valores, etapa 168) |  |
| I321 | regras-docs | doc | Doc: INVENTARIO_FUNCIONALIDADES.md (seções de missões, penalidade e funções) | INVENTARIO_FUNCIONALIDADES.md:184-194, 692-697, 950-963 | so_doc | descartar | nenhum |  |
| I322 | regras-docs | doc | Doc: RPCs de tarefa sem chamador e cargos travados | docs/estado/03-hooks-services-lib.md:444-457; docs/estado/02-componentes.md:309-311, 659, 699 | so_doc | so_ideia | doc (evidência para a decisão) |  |
| I323 | regras-docs | doc | Doc: Bitrix24 e entrada externa removidos; desenhar do zero | docs/agentes/regras-dominio.md:12-21; docs/estado/06-integracoes.md:45-46, 206-210; docs/estado/05-edge-functions.md:44-46, 56 | so_doc | so_ideia | doc (apoio à limpeza RB-207) | edge/tarefas-inbox/index.ts:1-22 |
| I324 | regras-docs | doc | Doc: vocabulário 'missão' no lugar de 'quest' | docs/agentes/regras-dominio.md:91; contradição em src/components/HelpTooltip.tsx:55 | so_doc | so_ideia | doc (vocabulário do extrato de pontos por tarefa) |  |
| I325 | regras-docs | doc | Doc: GAMIFICATION_AUDIT_REPORT.md | GAMIFICATION_AUDIT_REPORT.md:7-31 | so_doc | descartar | nenhum |  |
| I326 | testes-dados | teste | Testes do cadastro de cargos (listar, criar, editar, excluir, só ativos) | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:45-101 | usado | descartar | nenhum (cargo é dado mestre do DP V3) |  |
| I327 | testes-dados | teste | Testes dos modelos de tarefa por cargo (position_task_templates) | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:103-145 | parcial | so_ideia | promo-tarefas sql (recorrência de verdade: coluna na regra + gerador; etapa 171/C-08 do plano de 200) | /home/user/promo-tarefas/src/hooks/tasks/recorrencia.ts:13-92 (daily/weekly/monthly, próximo prazo em dia útil e chave por ocorrência; só função pura, sem coluna no SQL e sem gerador). regras_tarefa (/home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:317-336) tem sla_horas_uteis e checklist_modelo, mas só dispara por evento e não tem agenda. |
| I328 | testes-dados | teste | Testes do vínculo pessoa-cargo (cargo primário) | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:147-192 | usado | descartar | nenhum (DP V3) |  |
| I329 | testes-dados | teste | Testes de pontuação de tarefa (task_scores + RPC complete_task_score) | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:194-232 | morto | descartar | Task Gifts camada de pontos (só como lembrete do que NÃO fazer) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:125-236 (concluir, cancelar, reabrir e a troca done/cancelled publicam evento v2) |
| I330 | testes-dados | teste | Testes de penalidade manual e regras de penalidade | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:234-288 | parcial | descartar | nenhum | /home/user/promo-tarefas/edge/testes/ponte.test.ts:305-361 (varredura diária: 1 evento por tarefa atrasada por dia útil) e :472-484 (tarefa própria sai marcada 'propria' em tarefa.atrasada) |
| I331 | testes-dados | teste | Testes da estatística de tarefas do usuário (getUserTaskStats) | /home/user/adm01-debug/task_gifts_v2/src/test/positionsService.test.ts:290-344 | morto | adaptar | Task Gifts camada de pontos (extrato de pontos por tarefa, etapa 175/C-12) | /home/user/promo-tarefas/src/hooks/tasks/workItemAggregates.ts:270-299 (kpis: atrasadas, hoje, fazendo, concluídas em 7 dias e tempos médios, sem pontos), com teste em /home/user/promo-tarefas/src/hooks/tasks/__tests__/workItemAggregates.test.ts:257-276 |
| I332 | testes-dados | teste | Teste de tela: Novo cargo abre e salva o formulário | /home/user/adm01-debug/task_gifts_v2/src/test/cargoDialogoTela.test.tsx:34-54 | usado | descartar | nenhum |  |
| I333 | testes-dados | teste | Teste: excluir cargo pede confirmação e mostra quantas pessoas ocupam | /home/user/adm01-debug/task_gifts_v2/src/test/acaoDestrutivaConfirma.test.tsx:38-60 | usado | so_ideia | promo-tarefas front (excluir regra ou quadro mostrando quantas tarefas abertas dependem dele) |  |
| I334 | testes-dados | teste | Teste: atualizar modelo de tarefa não envia o cargo expandido | /home/user/adm01-debug/task_gifts_v2/src/test/clientUpdatePayloads.test.ts:73-76 | usado | descartar | nenhum | /home/user/promo-tarefas/src/hooks/tasks/__tests__/useWorkItemDraft.test.tsx:99-150 (patch mínimo: só o campo alterado vai para o banco) |
| I335 | testes-dados | teste | Teste: taxa de entrega no prazo (alto potencial) | /home/user/adm01-debug/task_gifts_v2/src/test/highPotentialService.test.ts:159-173 | usado | so_ideia | Task Gifts camada de pontos (indicador 'no prazo' calculado a partir de tarefa.concluida v2, com atraso_horas_uteis = 0 contando como no prazo) | /home/user/promo-tarefas/src/hooks/tasks/workItemAggregates.ts:270-299 (kpis conta atrasadas, mas não calcula taxa de entrega no prazo) |
| I336 | testes-dados | teste | Testes do serviço de quests (CRUD de missão com etapas) | /home/user/adm01-debug/task_gifts_v2/src/test/questsService.test.ts:61-150 | usado | descartar | nenhum (quests ficam como jogo no Task Gifts) |  |
| I337 | testes-dados | teste | Teste: conclusão de quest repetida não repete nenhum efeito | /home/user/adm01-debug/task_gifts_v2/src/test/questCreditadaUmaVez.test.ts:63-92 | usado | adaptar | Task Gifts camada de pontos (consumidor de tarefa.concluida) | /home/user/promo-tarefas/edge/testes/idempotencia.test.ts:57-118 (lado de quem publica e de quem recebe: 2 envios = 1 linha) |
| I338 | testes-dados | teste | Teste: criar quest + etapas sem duplicar ao tentar de novo | /home/user/adm01-debug/task_gifts_v2/src/test/questCriaAtomica164.test.tsx:48-95 | usado | so_ideia | promo-tarefas sql (teste de ordem do checklist do modelo) | /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:984-987 (checklist do modelo inserido na mesma transação, com ordinality) |
| I339 | testes-dados | teste | Teste de tela 'Minhas missões': uma etapa por vez | /home/user/adm01-debug/task_gifts_v2/src/test/minhasMissoes.test.tsx:60-93 | usado | so_ideia | promo-tarefas front (opção futura de checklist sequencial) | /home/user/promo-tarefas/src/hooks/tasks/__tests__/checklistObrigatorio.test.ts:22-38 (podeConcluir; não há modo sequencial) |
| I340 | testes-dados | teste | Testes do QuestBuilder em 3 etapas | /home/user/adm01-debug/task_gifts_v2/src/test/questBuilderEtapas157.test.tsx:77-136 | usado | descartar | nenhum | /home/user/promo-tarefas/src/components/tasks/__tests__/NewTaskDialog.criacao.test.tsx (criação de tarefa com validação própria) |
| I341 | testes-dados | teste | Testes do QuestBuilder em modo edição (permissão de autor) | /home/user/adm01-debug/task_gifts_v2/src/test/questBuilderEdicao.test.tsx:93-210 | usado | so_ideia | promo-tarefas (regra de quem edita o quê) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:485-519 (trava do prazo: só o criador, o chefe do responsável ou o servidor mudam o prazo) |
| I342 | testes-dados | teste | Testes da guarda de alterações não salvas no QuestBuilder | /home/user/adm01-debug/task_gifts_v2/src/test/questBuilderDescarte.test.tsx:75-151 | usado | descartar | nenhum | /home/user/promo-tarefas/src/components/tasks/__tests__/NewTaskDialog.descarte.test.tsx:149-191; /home/user/promo-tarefas/src/components/tasks/shared/WorkItemSheet.tsx:266 ('Descartar alterações?') |
| I343 | testes-dados | teste | Testes do rascunho local do QuestBuilder (useDraftAutosave) | /home/user/adm01-debug/task_gifts_v2/src/test/questBuilderRascunho149.test.tsx:44-119 | usado | adaptar | promo-tarefas front (NewTaskDialog), opcional |  |
| I344 | testes-dados | teste | Teste de validação do formulário de quest (limites) | /home/user/adm01-debug/task_gifts_v2/src/test/validacaoQuestBuilderForm.test.ts:20-46 | usado | so_ideia | Task Gifts camada de pontos (teto de pontos por tarefa, etapa 170/C-07) |  |
| I345 | testes-dados | teste | Teste: gestor atribui missão a um colaborador | /home/user/adm01-debug/task_gifts_v2/src/test/atribuirQuest.test.tsx:43-55 | usado | descartar | nenhum | /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:362 (responsavel_id, colaborador do DP V3) |
| I346 | testes-dados | teste | Teste: abrir item destacado vindo da busca global | /home/user/adm01-debug/task_gifts_v2/src/test/buscaGlobalQuestDestacada.test.tsx:41-62 | usado | so_ideia | promo-tarefas front (link direto para a tarefa vencendo o filtro) | /home/user/promo-tarefas/src/components/tasks/TasksModule.tsx:62,302-306 (lê ?task= e abre a tarefa); :181-195 (grava e apaga o parâmetro) |
| I347 | testes-dados | teste | Testes de conclusão de quest no perfil (crédito e contador) | /home/user/adm01-debug/task_gifts_v2/src/test/profilesService.test.ts:346-361,405-416 | usado | descartar | nenhum |  |
| I348 | testes-dados | teste | Testes do relatório de abandono (quests iniciadas e não concluídas) | /home/user/adm01-debug/task_gifts_v2/src/test/engagementReportsService.test.ts:63-110 | usado | so_ideia | promo-tarefas front (KPI de gestão 'começou e não fechou') | /home/user/promo-tarefas/src/hooks/tasks/workItemAggregates.ts:270-299 (kpis já usa started_at/completed_at para tempo de ciclo) |
| I349 | testes-dados | teste | Teste: dificuldade maior pesa mais na competência | /home/user/adm01-debug/task_gifts_v2/src/test/competencyService.test.ts:71-90 | usado | so_ideia | Task Gifts camada de pontos (peso por tipo de tarefa, etapa 169/C-06) |  |
| I350 | testes-dados | teste | Teste do aviso 'quest atribuída' | /home/user/adm01-debug/task_gifts_v2/src/test/notificationsService.test.ts:201-205 | usado | descartar | nenhum (avisos saem pelo Zapp, DD-80) | /home/user/promo-tarefas/src/hooks/tasks/__tests__/useWorkItemNotifications.test.ts:23-60 |
| I351 | testes-dados | teste | Teste da criação de webhook usando o evento 'task.completed' | /home/user/adm01-debug/task_gifts_v2/src/test/webhookCriacaoReplace.test.tsx:34-60 | parcial | descartar | limpeza (RB-207) | /home/user/promo-tarefas/contratos/eventos (tarefa.concluida, cancelada, reaberta, atrasada, criada, atualizada) |
| I352 | testes-dados | teste | Testes de missões de departamento (progresso por período e resgate) | /home/user/adm01-debug/task_gifts_v2/src/test/missionsService.test.ts:61-371; /home/user/adm01-debug/task_gifts_v2/src/test/missionClaimRpc.test.ts:40-67; /home/user/adm01-debug/task_gifts_v2/src/test/unit-legado/missoes.test.ts:43-53 | parcial | so_ideia | Task Gifts camada de pontos (etapa 172/C-09: missão ligada a conjunto de tarefas) |  |
| I353 | testes-dados | teste | Simulação do gatilho 'pacote de cartas por tarefa no prazo' | /home/user/adm01-debug/task_gifts_v2/src/test/cardPackTriggers.simulation.test.ts:20-60,164-182 | morto | adaptar | Task Gifts camada de pontos (testes do consumidor de tarefa.concluida/cancelada/reaberta) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:171-236 (concluir, cancelar, reabrir e troca done/cancelled geram eventos) |
| I354 | testes-dados | teste | Simulação do gatilho 'dano no chefão por tarefa no prazo' | /home/user/adm01-debug/task_gifts_v2/src/test/bossAutoHooks.simulation.test.ts:88-111,157-174 | morto | adaptar | Task Gifts camada de pontos (mesma bateria do item anterior) |  |
| I355 | testes-dados | teste | Simulação do gancho da guerra de departamentos por tarefa | /home/user/adm01-debug/task_gifts_v2/src/test/warAutoHooks.simulation.test.ts:166-212,257-283 | morto | so_ideia | Task Gifts camada de pontos (regra: atraso desconhecido não dá bônus) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:151-170 (tarefa sem prazo sai sem campo de atraso) |
| I356 | testes-dados | teste | Simulação do dano de tarefa no chefão (valor e multiplicador) | /home/user/adm01-debug/task_gifts_v2/src/test/bossBattle.simulation.test.ts:57-72 | morto | so_ideia | Task Gifts camada de pontos (decisão I9: o combo vale para ponto de tarefa?) |  |
| I357 | testes-dados | regra_de_negocio | Padrão 'regra em função pura + simulação de centenas de cenários' | /home/user/adm01-debug/task_gifts_v2/src/lib/cardPackTriggers.ts:1-22,83-92; /home/user/adm01-debug/task_gifts_v2/src/lib/bossAutoHooks.ts:1-20,133-150 | parcial | so_ideia | Task Gifts camada de pontos (escrever a regra de pontos como função pura + simulação e conferir contra o SQL) | /home/user/promo-tarefas/src/hooks/tasks/__tests__/prazoUtil.test.ts:7-83; /home/user/promo-tarefas/src/hooks/tasks/__tests__/horasUteis.test.ts; /home/user/promo-tarefas/edge/testes/ponte.test.ts:85 (mesma conta de horas úteis conferida no banco) |
| I358 | testes-dados | teste | Teste de banco: penalidade só pelo servidor e nunca negativa | /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/forjas-criticas.sql:8,29-35,76-90,104-110; /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/esquema-forjas-criticas.sql:29-53 | usado | adaptar | Task Gifts camada de pontos (testes de banco do débito de atraso e do estorno) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:372-382 (varredura só como service_role) |
| I359 | testes-dados | teste | Teste de banco: origem 'task' de carta/raspadinha recusada do navegador | /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/forjas-criticas.sql:270-300 | usado | adaptar | Task Gifts camada de pontos (crédito de tarefa só pela caixa de entrada de eventos) |  |
| I360 | testes-dados | teste | Teste de banco: resgate de missão uma vez, só do titular | /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/missao-e-kudos.sql:8-41,85-96 | usado | adaptar | Task Gifts camada de pontos (etapa 172/C-09 e extrato) |  |
| I361 | testes-dados | teste | Teste de banco: liga semanal soma só o extrato do servidor | /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/liga-xp-no-servidor.sql:15-136 | usado | adaptar | Task Gifts camada de pontos (provar que ponto de tarefa lançado no extrato entra no ranking semanal uma vez só) |  |
| I362 | testes-dados | regra_de_negocio | Chave única do extrato de pontos (economy_grants) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20261230000000_economia_valor_no_servidor.sql:42-51 | usado | adaptar | Task Gifts camada de pontos (contrato do lançamento de tarefa: kind 'task' + source_id = evento_id) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:171-202 (reabrir e concluir de novo gera evento novo) |
| I363 | testes-dados | teste | Harness de teste de RPC em Postgres descartável | /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/rodar.sh:1-37; /home/user/adm01-debug/task_gifts_v2/scripts/db-tests/README.md | usado | descartar | nenhum | /home/user/promo-tarefas/scripts/testar-banco.sh:1-104 (motor local initdb/pg_ctl ou docker, dois bancos, aplica 2x, roda edges) |
| I364 | testes-dados | teste | Testes ponta a ponta (Playwright) | /home/user/adm01-debug/task_gifts_v2/tests/e2e/smoke.spec.ts; /home/user/adm01-debug/task_gifts_v2/tests/e2e/happy-paths.spec.ts:18-50; /home/user/adm01-debug/task_gifts_v2/tests/e2e/autenticado.spec.ts:33-40; /home/user/adm01-debug/task_gifts_v2/tests/auth-flow.spec.ts | usado | descartar | nenhum | /home/user/promo-tarefas/edge/testes/bancada-corrente.ts (evento vira tarefa com prazo e aparece para o responsável) |
| I365 | testes-dados | teste | Simulação do bingo (cartela e créditos) | /home/user/adm01-debug/task_gifts_v2/src/test/bingoRpc.simulation.test.ts:218-447 | usado | descartar | nenhum (jogo do Task Gifts) |  |
| I366 | testes-dados | teste | Testes da configuração da guerra com a métrica 'tarefa_concluida' | /home/user/adm01-debug/task_gifts_v2/src/test/departmentWarAdminService.test.ts:326-329; /home/user/adm01-debug/task_gifts_v2/src/test/departmentWarConfig.simulation.test.ts:66,123-131,300 | usado | descartar | nenhum (jogo); avisar o dono |  |
| I367 | testes-dados | dado | Tabela de pontos embutida na conclusão de tarefa (sem modelo de cargo) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:294-305 | morto | adaptar | Task Gifts camada de pontos (valores iniciais, decisão 4 da análise; etapa 168/C-05) |  |
| I368 | testes-dados | regra_de_negocio | Regra antifraude: declarou 'no prazo' depois do prazo vira 'atrasada' | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:262-271 | morto | so_ideia | Task Gifts camada de pontos (confiar no atraso_horas_uteis do evento v2) | /home/user/promo-tarefas/edge/testes/ponte.test.ts:125-150,237-250 (o atraso é medido pelo dono em horas úteis, mesmo se o prazo muda no mesmo clique) |
| I369 | testes-dados | dado | Pontos-padrão do modelo por cargo (catálogo vazio) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-35; /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:273-293 | morto | so_ideia | promo-tarefas sql (recorrência + SLA na regra) + Task Gifts camada de pontos (valores) | /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:317-336 (regras_tarefa: sla_horas_uteis, checklist_modelo); /home/user/promo-tarefas/src/hooks/tasks/recorrencia.ts:13-92 (frequência, só função pura) |
| I370 | testes-dados | dado | Regras de penalidade semeadas (6 faixas) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:319-326 | morto | adaptar | Task Gifts camada de pontos (tabela de penalidade, etapa 168/C-05; decisão do dono) | /home/user/promo-tarefas/src/hooks/tasks/prazoUtil.ts:110-125 (régua do prazo em dias, de 'hoje' a 'mais de 30 dias') |
| I371 | testes-dados | dado | Casas do bingo ligadas a tarefa | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20260727222655_16b4a067-5707-4794-9cba-be5694907056.sql:434-440; /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20260806232000_bingo_rpcs_only.sql:18-30 | morto | so_ideia | Task Gifts (jogo) recebendo contagem de tarefa.concluida; ideia para a etapa 172/C-09 |  |
| I372 | testes-dados | dado | Lista de desafios semanais (challenge_templates) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20261245010000_fatos_da_economia_no_servidor.sql:40-51 | usado | descartar | nenhum (fica como jogo no Task Gifts) |  |
| I373 | testes-dados | dado | Lista de missões de mentoria (seed) | /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20251213150249_671a194d-3559-428d-b0f0-ffbc991d82de.sql:141-149 | parcial | descartar | nenhum |  |
| I374 | testes-dados | dado | Valores de jogo disparados por tarefa (pacote de 3 cartas, dano 10) | /home/user/adm01-debug/task_gifts_v2/src/lib/cardPackTriggers.ts:31; /home/user/adm01-debug/task_gifts_v2/src/lib/bossBattle.ts:33-37; /home/user/adm01-debug/task_gifts_v2/supabase/migrations/20260728123140_f03388ee-e8bd-41ab-8096-ce007be8f3b2.sql:40-55 | morto | descartar | Task Gifts (continua como está; passa a disparar quando houver tarefa) |  |
| I375 | testes-dados | dado | Dados de tarefa em produção (o que há para migrar) | RELATORIO-BANCO-TASK-GIFTS.md (relatório de banco de produção, não versionado):147-167; RELATORIO-BANCO-TASK-GIFTS-COMPLETO.md (relatório de banco de produção, não versionado):47,57-58 | morto | descartar | nenhum |  |
