# BX-B3: kanbans de tarefas, gatilhos e integrações do Bitrix24

Leitura feita ao vivo em 06/12/2026, só com métodos de leitura (`*.get`, `*.list`, `*.getlist`, `*.stages.get`), pelo `bx-leitura.sh`, a no máximo 2 chamadas por segundo e com trava contra métodos de escrita. Também li o n8n pelo MCP oficial e os repositórios herdeiros com `git grep origin/main` (os 15 repositórios estavam com `origin/main` de 06/12/2026).

As respostas cruas estão em `validacao/bx2/B3/`, já sem segredos. Nos campos de senha, login e token ficou só `<<REMOVIDO: segredo>>`. As tarefas foram salvas sem título, e de pessoas aparece só o cargo.

## 1. Resumo em 10 linhas

1. **As tarefas do Bitrix estão em uso.** De 01/10 a 05/12/2026 foram criadas 107 tarefas avulsas (79 só desde 01/11). Quem mais cria é o Diretor e a Coordenação de Gravação; a tarefa vai para vendas, compras, arte-final, laser e financeiro. Todas têm prazo, 17 estão atrasadas e a maioria fecha no mesmo dia. **Nenhum sistema novo herda isso:** o dono definiu que o Task Gifts não é sistema de tarefas (plano 14, TG-01).
2. **A telefonia do Bitrix está em uso.** Foram 1.768 ligações desde 01/11 (1.565 de saída e 914 gravadas), quase todas pela linha "Promo Brindes Principal" da operadora Fale Fácil. Quem mais liga: Analista Financeiro (731), Executivo de Vendas (695) e Logística (221).
3. **Os "~17 leads por dia" vêm das ligações, não de clientes novos.** Dos 474 leads criados desde 01/11, 473 são da origem `CALL` (o portal deu a ela o nome "Marketing \| Whatsapp"). Quem cria o lead é quem fez a ligação, inclusive o financeiro (142) e a logística (59), e todos continuam na etapa "Não designado". Isso corrige a 8.5 do manual.
4. **O Canal Aberto de WhatsApp (Whatcrm, linha 44) parou em 18/03/2026.** Ele gerou 1.217 leads no total. A fila tem só o Diretor. Os leads por e-mail (5.385 no total) foram até 25/11/2026.
5. **Gatilhos, robôs de aplicativo, eventos de saída e placements não podem ser lidos por esta credencial.** O Bitrix responde "Application context required" ou `insufficient_scope`. O "0 gatilhos" continua valendo pela auditoria de 27/11 (459 telas de automação vazias). O `[]` que a V6 B-05 registrou não se repete hoje.
6. **Webhooks de saída: 21 chamadas em 20 BizProc**, todas para o n8n (`webhook.atomicabr.com.br` e `n8n.atomicabr.com.br`), mais uma para o endereço falso "seu n8n" (4624). O casamento com os fluxos do n8n ficou assim: 12 confirmados, 7 só pelo nome, 1 sem fluxo encontrado. Todos os confirmados aceitam chamada **sem credencial**.
7. **Herdeiros:** Lalamove V2 (cancelar, trocar motorista, taxa de urgência) e Loggi (ranking de transportadoras) já têm o que esses fluxos fazem. Ainda não existem: consulta de CNPJ no Singu, dados da empresa no pedido do Champions, grupo do produto, fornecedor por técnica, validação de chave PIX no Finance e o evento `lead.criado`.
8. **Achado novo:** a agenda de máquinas da produção (módulo "Booking") tem **50 máquinas/estações** cadastradas em 15 tipos (silk, laser, tampografia, prensa, DTF etc.). Só houve 8 reservas de teste, em set–out/2025. O herdeiro é o Fast, que hoje só agenda por dia (`jobs.scheduled_date`).
9. **Estão sem uso:** 26 grupos de trabalho (21 só com o dono e sem tarefas visíveis), 12 listas (zero a dois itens), 17 formulários (8 leads na vida toda), 2 RPA e 5 calendários da empresa (1 evento). Também está sem uso a tarefa recorrente do usuário "Comprovantes", parada desde 10/2024 com 158 tarefas pendentes.
10. **Segurança:** `voximplant.sip.get` devolve as **senhas SIP das 5 linhas em texto aberto** para quem usar o servidor MCP sem autenticação. O fluxo n8n "PIX - Validacao" faz `UPDATE` sem filtro na tabela de chaves PIX, o que anula a trava antifraude.

## 2. Inventário completo

### 2.1 Grupos de trabalho e seus kanbans de tarefas

Fontes: `sonet_group.get` (26 grupos, todos ativos e marcados como projeto/extranet), `sonet_group.user.get` e `task.stages.get` por grupo.

| ID | Grupo | Dono (cargo) / membros (cargo) | Etapas do kanban de tarefas | Tarefas visíveis* |
|---|---|---|---|---|
| 20 | TIME \| COMERCIAL \| CLOSER | Diretor / Prospecção, Coord. Tecnologia (mod.), 2 Executivos de Vendas (mod.) | Novas → Em andamento → Concluído | 0 |
| 26 | TIME \| ARTES \| CRIAÇÃO | Diretor / Prospecção, Coord. Tecnologia, Coord. Arte-Criação (mod.), Designer, 1 sem cargo | Aguardando → Em andamento → Revisão Pendente → Concluída → "Nome" | 22 (19 em "Aguardando", pendentes; robô "Revisão de Layout" de 11/2025 + 2 "BRIEFING") |
| 30 | TIME \| COMPRAS | Diretor / Prospecção, 1 sem cargo | Compra pendente → Materiais compros → Gravação pendente → Aprovar Fechamento → Concluída → Pendências | 2 (concluídas, 10/2024) |
| 32 | TIME \| ARTES \| FECHAMENTO O.S | Diretor / Prospecção, Coord. Tecnologia (mod.), Coord. Arte-Final (mod.) | Novas → Em andamento → Concluído | 0 |
| 38 | Fluxo de Gravação (teste) | Coord. Gravação / Técnico Serigrafia | sem acesso (ACCESS_DENIED) | 3 (06/2025, concluídas) |
| 40 | SCRIPT PROSPECÇÃO | Executivo de Vendas | sem acesso | 0 |
| 46 | TIME \| FINANCEIRO \| CONTAS A RECEBER | Diretor | Nova → Em andamento → Concluída | 0 |
| 48 | TIME \| COMERCIAL \| SDR | Diretor / Executivo de Vendas | Nova → Em andamento → Concluída | 0 |
| 50 | TIME \| COMPRAS \| LOGÍSTICA | Diretor | idem | 0 |
| 52 | TIME \| LOGÍSTICA | Diretor | idem | 0 |
| 54 | TIME \| EXPEDIÇÃO \| ENTRADA | Diretor | idem | 0 |
| 56 | TIME \| EXPEDIÇÃO \| SAÍDA | Diretor | idem | 0 |
| 58 | TIME \| MANUSEIO \| EMBALAGEM | Diretor | idem | 0 |
| 60 | TIME \| ESTOQUE \| TRIAGEM | Diretor | idem | 1 (11/2025) |
| 62 | TIME \| GRAVAÇÃO | Diretor | idem | 0 |
| 64 | TIME \| FINANCEIRO \| CONTAS A PAGAR | Diretor | idem | 0 |
| 66 | TIME \| DEPARTAMENTO PESSOAL | Diretor | idem | 0 |
| 68 | TIME \| RH \| MELHORES TALENTOS | Diretor | idem | 0 |
| 70 | TIME \| TECNOLOGIA \| SISTEMAS \| PROCESSOS | Diretor | idem | 0 |
| 76 | TIME \| GRAVAÇÃO \| SERIGRAFIA | Diretor / 2 Técnicos Serigrafia, Coord. Gravação | idem | 0 |
| 78 | TIME \| GRAVAÇÃO \| LASER | Diretor | idem | 0 |
| 80 | TIME \| GRAVAÇÃO \| TAMPOGRAFIA | Diretor | idem | 0 |
| 92 | Missões - Compras | (sem cargo) / Analista de Compras, Coord. Compras | sem acesso | 1 (05/2026) |
| 98 | PROPOSTA - VENDEDOR THEO | Executivo de Vendas / Coord. Arte-Final, Coord. Arte-Criação, Designer | sem acesso | 0 |
| 100 | IMPORTADORA | Executivo de Vendas / Coord. Arte-Criação, Designer | sem acesso | 0 |
| 102 | COMPRAS - VENDEDOR THEO | Executivo de Vendas | sem acesso | 0 |

\* **Limite da leitura:** a credencial é do usuário 1 (Diretor, admin) e `tasks.task.list` mostra só **505 tarefas**. Os números de tarefa vão até 3926, então há tarefas que este usuário não enxerga. Contagens por grupo fechado: NÃO VERIFICADO. Os 26 grupos também têm pasta própria no Drive (`disk_storages.json`).

### 2.2 Tarefas (`tasks.task.list`, 505 visíveis)

| Corte | Número |
|---|---|
| Por status | pendente 253 · concluída 251 · em andamento 1 |
| Sem grupo / em grupo | 476 / 29 |
| Criadas por ano | 2019:1 · 2020:2 · 2021:18 · 2022:25 · 2023:91 · 2024:84 · 2025:81 · **2026:203** |
| 2026 por mês | jan 20 · fev 17 · mar 8 · abr 18 · mai 9 · jun 7 · jul 9 · ago 4 · set 4 · **out 28 · nov 71** · dez (até 05) 8 |
| Desde 01/10/2026 | 107 tarefas, todas sem grupo e todas com prazo; 87 concluídas, 17 atrasadas abertas; mediana de 0 dias para concluir |
| Quem cria → para quem (desde 01/10) | Coord. Gravação → Executivo de Vendas 28 · Diretor → Executivo de Vendas 10 · Coord. Gravação → Arte-Final 9, → Compras 8, → Técnico Laser 8, → Analista Financeiro 5 · Coord. Tecnologia → Logística 4 · Diretor → Compras 4 · outros |
| Ligadas ao CRM (`UF_CRM_TASK`) | 4 (Artes 1114 e orçamento) |
| Recorrentes (`REPLICATE=Y`) | 3 modelos do usuário "Comprovantes": "MANDAR VENDAS", contas de internet e uma terceira. Geraram tarefas de 10/2021 a 10/2024 e pararam (158 pendentes) |
| Subtarefas | 2 |
| Checklist | existe e está em uso (ex.: tarefa de 05/12 com checklist) |
| Campos extras | `UF_CRM_TASK`, `UF_TASK_WEBDAV_FILES`, `UF_MAIL_MESSAGE`, `UF_TEST`, `UF_TEST_MEGA` (`task_userfields.json`) |

Assuntos das tarefas recentes (classificados por mim, sem copiar texto): ajuste de produção e prova de gravação (cor, posição, teste DTF, calibrar máquina), pedido de compra de insumo (fita, ribbon, DTF), cobrar pagamento ou pagar diária, rastrear volume perdido, liberar motorista só depois da conferência, pós-venda manual para entrega sem mensagem automática, preencher endereço com ViaCEP.

### 2.3 Modelos de tarefa, fluxos e scrum

| Recurso | Resultado |
|---|---|
| `tasks.template.list` | 0. Esta credencial só vê os modelos do próprio usuário; os 3 modelos recorrentes do "Comprovantes" não aparecem |
| Fluxos de tarefa (`tasks.flow.Flow.get` id 1–20) | nenhum existe |
| Scrum (`tasks.api.scrum.sprint.list`) | 0 sprints |
| "Meu plano" do Diretor | etapas: Não planejada → Para ser feita esta semana → "teste 02" … |

### 2.4 Gatilhos, robôs de aplicativo, eventos e placements

| Método | Resposta hoje |
|---|---|
| `crm.automation.trigger.list` | `ACCESS_DENIED: Application context required` |
| `bizproc.robot.list` / `bizproc.activity.list` | idem |
| `event.get` (webhooks de saída por evento) | `WRONG_AUTH_TYPE` |
| `placement.get` / `placement.list` | `insufficient_scope` |
| `imconnector.list`, `messageservice.sender.list`, `crm.activity.type.list`, `sign.b2e.*` | negado (credencial de webhook de entrada) |
| `app.info` | mostra só os escopos da própria credencial (71 escopos, entre eles `ai_admin`, `bizproc`, `telephony`, `sign.b2e` e `vibecodeconnector`) |

Conclusão: a credencial é um **webhook de entrada**, não um aplicativo. O "0 gatilhos" vale pela auditoria de 27/11 (plano 24 §3.2: bloco TRIGGERS vazio nas 459 telas). Hoje esta credencial não consegue confirmar isso de novo. Fica NÃO VERIFICADO quais aplicativos estão instalados: aparecem como bots o Whatcrm, o MANUS e o "Calls syncconnector".

**Robôs ativos nos leads (achado novo):** `bizproc.workflow.instance.list` mostra 28 processos rodando.
- 27 usam o modelo **1** e estão em leads criados entre 04 e 05/12. O modelo 1 não aparece na lista dos 170 modelos: é o conjunto de robôs do Lead, com espera.
- 1 usa o modelo **1306**, no Lalamove 1690, e está travado desde 11/03/2026. É o "processo travado do Lalamove" do item BX-10.

### 2.5 Webhooks de saída (dentro dos BizProc) cruzados com o n8n

Fonte: a árvore dos 170 modelos baixada pelo B2 (`bx2/B2/tpl/`) e o detalhe dos fluxos pelo conector n8n. Resultado em `bx2/B3/webhooks_saida_bizproc.json` e `webhooks_n8n_mapa.json`. Os caminhos com código aleatório aparecem cortados, porque funcionam como senha (o webhook não pede credencial).

| BizProc (disparo) | Onde | Chama | Fluxo n8n | Casamento | O que faz |
|---|---|---|---|---|---|
| 4482 Buscar Dados Cadastrais – Cliente (manual) | Empresa | `webhook…/dados-bitrix-cliente` | Busca dados cadastrais (h6k3…) | CONFIRMADO | Consulta CNPJá/Sintegra e preenche a empresa; se der erro, comenta (o ramo de erro do cliente tem erro de sintaxe) |
| 4484 … Fornecedor/Transportadora (manual) | Empresa | `…/dados-bitrix-fornecedor` | mesmo fluxo, 2º gatilho | CONFIRMADO | idem, nos campos de fornecedor |
| 4486 Buscar Última Atualização (manual) | Empresa | `…/ultima-atualizacao` | Buscar última Atualização (jWQt…) | CONFIRMADO | Grava data e autor da última alteração da empresa em 2 campos |
| 4488 Atribuir Contatos ao Responsável (manual) | Empresa | `…/rodizio-clientes` | Rodizio de Cliente (HLPy…) | CONFIRMADO | Troca o dono de todos os contatos da empresa |
| 4492 Trocar Motorista – LOG | SPA 1690 Lalamove | `…/d17207a3…` (motivo, pedido, motorista) | Trocar Motorista (Z1vK…) | POR NOME | fluxo sem acesso pelo conector |
| 4494 Cancelar Pedido – LOG | 1690 | `…/c0834c11…` | Cancelar Corrida Lalamove (Ij0a…) | POR NOME | idem |
| 4496 Taxa de Urgência – LOG | 1690 | `…/1ae073bf…` (taxa) | Taxa de Urgencia (wllV…) | POR NOME | idem |
| 4536 Adiciona Dados da Empresa (ao criar e editar) | Negócio | `n8n…/Adiciona-Dados-Empresa` e `…/CNPJ-Endereço-diferente` | Adicionar Dados da Empresa no Negocio (7Rmm…) / Buscar Empresa Endereço Entrega Diferente (lLzy…) | CONFIRMADO / POR NOME | Copia razão social, IE e endereço da empresa para o negócio; entrega em CNPJ diferente |
| 4542 Grupo de Produtos (ao editar) | Negócio | `webhook…/067db06c…` | Classificar Grupo Produto (YYJq…) | CONFIRMADO | Classifica o item: **FABRICADO-PERSONALIZADO, FABRICADO-LISO ou PRONTA ENTREGA-LISO** (a partir de um campo do produto) |
| 4544 Grupo de Produtos | Item 2054 | idem | idem | CONFIRMADO | idem |
| 4582 Adicionar Fornecedor | Solicitação Revenda 2212 | `…/atualizar-fornecedores-spa` | Adiciona Fornecedores por Produto (Dqw…) | CONFIRMADO | Grava o fornecedor principal e os secundários do produto |
| 4600 Adiciona Fornecedores | Cotações Comercial 2018 | `n8n…/824687bb…` | **não encontrado** | — | NÃO VERIFICADO (o candidato ainda não aberto é "Criar SPA COT COMPRAS GRAVAÇÃO") |
| 4608 Adicionar Foto SKU Gravação | 2212 | `…/busca-fornecedores-compras-gravacao-totoSKU` | Buscar Fornecedores Compras Gravação (ERfh…) | CONFIRMADO | Baixa as fotos do SKU para o cartão |
| 4612 Buscar Gravações (ao editar) | 2212 | `…/busca-fornecedores-compras-gravacao` | idem, 1º gatilho | CONFIRMADO | Lista as empresas que fazem a técnica de gravação (o passo "Limpa Campo" grava na SPA errada, 2018) |
| 4624 WhatsApp Novo – N8N – EvoAPI | Contato | endereço falso "seu n8n" | — | — | morto (BX-09) |
| 4744 Quantidade Produto (ao editar) | 2274 | `n8n…/Quantidade-Produtos-Filiais` | Distribuição Produtos por Filial (k8C4…) | POR NOME | distribuição por filial |
| 4746 Editar Quantidade (ao editar) | 2274 | `…/Editar-Quantidade-Filial` | Editar Quantidade Filial – Devolução para Matriz (lHZJ…) | POR NOME | devolução da filial para a matriz |
| 4758 Ranking Transportadoras | Cotações Log 1218 | `…/Ranking-Transportadoras` | Ranking de Transportadoras (iafs…) | POR NOME | ranking |
| 4764 Validar Chave PIX / 4766 … Bloqueada | Contas a Pagar 1136 | `n8n…/pix-validar` | PIX - Validacao (zIIq…) | CONFIRMADO | Confere a chave na tabela `supplier_pix_keys`, comenta, muda a etapa, avisa o Financeiro pelo chat e dispara 4764/4766. **3 `UPDATE` sem filtro** |

Atividades nos 170 modelos: 21 WebHookActivity, 29 mensagens de chat, 26 notificações, 19 e-mails, 13 aprovações, 7 "iniciar outro processo" e 5 esperas. Nenhum modelo cria tarefa: as tarefas "Revisão de Layout" nascem do robô de etapa da SPA 1114, que a API não mostra.

### 2.6 Canais: Linhas Abertas, formulários, botão e e-mail

| Item | Configuração | Uso |
|---|---|---|
| Linha Aberta 44 "Canal Aberto Promo Brindes" | Cria **lead**; origem Whatcrm linha 34; fila = **só o Diretor**; atende todos ao mesmo tempo; sem bot de boas-vindas; sem horário de atendimento; mensagem de boas-vindas "Bem-vindo ao Canal Aberto da Promo Brindes. Você receberá uma resposta em breve, aguarde."; mensagem ao encerrar "Obrigado por fazer negócios conosco."; sem pesquisa de satisfação; sem meta de tempo de resposta | 1.217 leads no total; **último em 18/03/2026**. As linhas Whatcrm 46 e 48: 1 e 0 leads |
| Leads por e-mail (origem EMAIL) | caixa ligada ao CRM | 5.385 leads; último em 25/11/2026; a pasta "Arquivos de e-mail" do Drive tem arquivo até 03/12 |
| 17 formulários do CRM | 3 de "seleção de recurso" (agenda), 9 de "informações de contato" (3 repetidos), feedback e retorno de chamada | 8 leads de formulário na vida toda; último em 11/03/2026 |
| Botão do site (id 2, de 2019) | Canal Aberto + formulário de feedback + retorno de chamada | sem medida |
| Sites (landing) | 7: 3 lojas "PROMO BRINDES", "Products on Sale", "Chat enabled sales", "CRM Forms", "Página inicial" | sem medida |

### 2.7 Telefonia (só configuração e contagens)

| Linha | Nome | Operadora | Registro | Ligações desde 01/11 |
|---|---|---|---|---|
| reg65055 (padrão de saída) | Promo Brindes Principal | Fale Fácil (SIP na nuvem) | 408 Request Timeout* | 1.756 |
| reg65190 | Whatsapp - Ligações | Fale Fácil | 408* | 0 |
| reg65344 | Comercial (nome de vendedor) | Fale Fácil | 408* | 9 |
| reg67928 | Logística (nome) | Fale Fácil | 408* | 3 |
| reg68323 | Logística (nome) | Fale Fácil | **403 Forbidden** | 0 |

\* Mesmo com o registro em 408, as ligações acontecem: 1.768 desde 01/11, entre 45 e 109 por dia útil.

- **Tipo:** 1.565 de saída e 203 de entrada.
- **Ligadas a:** lead 1.639, contato 70, empresa 57.
- **Gravadas:** 914, guardadas no Drive em "Telefonia - chamadas gravadas" (pastas mensais até 12/2026).
- **Quem liga:** Analista Financeiro 731, Executivo de Vendas 695, Logística 221, Compras 91 e outros.
- **Linhas externas** (`telephony.externalLine.get`): nenhuma.

### 2.8 Bots (`imbot.bot.list`, 18)

CoPilot (do Bitrix) · Call Followup Bot (Bitrix) · Atendimento ao Cliente Bitrix24 · MANUS · AGENTE - MANUS · Joaquim - Bot · Whatcrm Template (Dev) (o único ligado a Linha Aberta) · Claude Full Bot Assistant · Claude (claude_mcp) · HelpDesk Bot · Bot API 213624 · **Ale** · **Bot Gravação** · **Bot Sentinela** · **Lia - Agente Financeiro** · **Maria - Bot** · Calls (syncconnector) · **LogiPromo**.

### 2.9 Listas universais e processos de lista

| Lista | Tipo | Campos | Itens |
|---|---|---|---|
| 78 Controle de Vale Mensal ("enviar mensagem para os colaboradores") | lista | só Nome | 0 |
| 70 ESTADOS | lista | Nome | 2 |
| 68 "0" | lista | Nome | 0 |
| 30 Respostas predefinidas do Canal Aberto | lista | Nome, Texto, Classificação | 1 |
| 66 SERVIÇO - GRAVAÇÃO - SERIGRAFIA | processo | Nome | 0 |
| 64 Atualizar dados | processo | Nome | 0 |
| 62 SOLICITAÇÃO DE CONTRATAÇÃO ("automatizar a solicitação de contratação de novos colaboradores") | processo | Nome | 1 |
| 23 Deixar Aprovação (licença/ausência, modelo de 2019) | processo | datas, tipo de ausência, aprovado, motivo | 1 |
| 21 Viagem de Negócios | processo | destino, datas, objetivo, despesa, moeda, documentos, aprovado | 0 |
| 19 Solicitações Gerais | processo | descrição, prioridade, destinatário | 0 |
| 17 Pedido de Compra | processo | montante, moeda, arquivo, confirmado | 2 |
| 15 Relatório de Despesas | processo | descrição, montante, moeda, recibos, confirmado | 0 |

As listas de grupo (`lists_socnet`) deram ACCESS_DENIED. Os processos 15–23 têm BizProc de aprovação (modelos 19–27).

### 2.10 Drive, agenda e outros

| Item | Achado |
|---|---|
| Armazenamentos | 1 Drive compartilhado, 26 de grupo, 14.039 de usuário, 0 de aplicativo. O armazenamento 9718 (6 BizProc de disco) não existe mais (`ERROR_NOT_FOUND`) |
| Drive compartilhado, pastas do processo | **Danfe** (≥150 arquivos; os mais novos de 12/2025; é onde o n8n "NFe Bling" grava) · **Arquivos de e-mail** (mensal, até 12/2026) · **Telefonia - chamadas gravadas** (mensal, até 12/2026) · Arquivos Temporários N8N (vazia) · Sentinela (relatório de 02/2026) · Whatsapp_Files (12/2025) · "Nova lousa.board" |
| Agenda de recursos (Booking) | **50 recursos** em 15 tipos: Silk Têxtil ST01–09 (9) · Silk Vinílico Plano SVP01–03 (3) · Silk Rotativo SVR01–05 (5) · Fiber Laser FB01–04 (4) · Laser CO2 LC01–02 (2) · Laser UV LUV01 (1) · Tampografia TP01–04 (4) · Prensa Térmica PRT01–11 (11) · Corte de Mídia CM01–03 (3) · Aplicação DTF-UV/Decalque AP01–03 + AP01 repetida (4) · Sublimação Caneca SC01–02 (2) · Hot Stamping HS01 (1) · Silk Decalque SD01 (1). Também há tipos de forno (FN01–03) sem recurso. A ligação sigla → tipo foi inferida pelo nome. Só 8 reservas (set–out/2025) |
| Recursos do calendário | 2 (SILK TÊXTIL, TAMPOGRAFIA), sem reserva |
| Calendários da empresa | 5: "DATA LIMITE - ENTREGA - PEDIDOS", "DATA LIMITE - ENVIO - PEDIDOS", "Contas a Pagar", "Novo calendário", "TREINAMENTOS". Só 1 evento em 2025–2026 (09/2025) |
| RPA | 2 fluxos "Novo fluxo de trabalho" (2 itens e 0 itens) |
| Modelos de documento | Fatura (Brasil), alterado em 25/11/2026 · Cotação (Brasil), de 2022 · "Teste" |
| Áreas digitais (`crm.automatedsolution.list`) | 19 áreas. Destaques: "Estoque Triagem - Excluir" (7 SPAs), "Automação - Agentes IA" (0 SPAs) |

## 3. Mapa de herança

Marcas: [CONSTRUÍDO] [CONSTRUÍDO, SEM TESTE] [PARCIAL] [A CONSTRUIR] [DEFEITO]. Evidências tiradas de `origin/main` em 06/12/2026.

| Item do Bitrix | Herdeiro | Passo / regra | Estado | Evidência |
|---|---|---|---|---|
| Tarefas avulsas delegadas (107 desde 01/10; prazo, checklist, atraso) | **sem herdeiro** (o dono tirou do Task Gifts: plano 14, TG-01 e quadro de repositórios) | 8.3 item 3 | [A CONSTRUIR] (falta decidir a casa) | Task Gifts: `supabase/migrations/20251223002456_a5001762….sql:18` (modelos de tarefa por cargo, diários/semanais/mensais) e `:50` (`task_scores` com `bitrix_task_id`); `src/services/positionsService.ts:304` (`createTaskScore`) e `:454` (`createBitrixTaskScore`) **ninguém chama** (só `completeTaskScore` em `src/hooks/usePositions.ts:179`) |
| Tarefas que um robô cria ("Revisão de Layout" na 1114) | Design (pendência no app dono) | P08–P11, TG-01 | NÃO VERIFICADO neste relatório (escopo do B1/B2) | — |
| Tarefa recorrente mensal (modelos "Comprovantes") | Task Gifts (modelo por cargo com frequência) ou Finance | — | [PARCIAL]: o modelo existe, mas nada gera as tarefas (nenhuma função agendada usa `position_task_templates`) | migration acima `:18-23` |
| Grupos "TIME \| <depto>" | o sistema de cada departamento (Champions, Design, Supply, Loggi, Estoki, Fast, Finance, DP V3) | — | sem conteúdo a migrar (grupos vazios) | §2.1 |
| Telefonia (5 linhas Fale Fácil, gravação, ligação → lead) | **Hello V3** (D8, D29) | P03–P05 | [PARCIAL]: gravação construída e testada (`src/hooks/__tests__/useCallRecording.test.ts`); tronco SIP só por variável (`.env.example:83-85`); o próprio inventário marca "telefonia_tronco_sem_health_check" (`inventario/estado/banco.json:31`); Fale Fácil sem integração (0 ocorrências) | — |
| Ligação/e-mail/WhatsApp vira lead | Hello / Zapp → evento `lead.criado` → Champions (dedupe pelo Singu) | D8, RN-06 | [A CONSTRUIR] | `lead.criado` tem 0 ocorrências em Zapp_Web_V2, Hello_V3, Champions e Singu_V2 |
| Canal Aberto (boas-vindas, fila, mensagem de encerramento, respostas prontas) | **Zapp V2** | P03–P05 | [CONSTRUÍDO] para respostas prontas (`src/hooks/chat/useQuickReplies.ts:133` + testes `QuickRepliesManager.*.test.tsx`), encerramento automático (`supabase/functions/auto-close-conversations/index.test.ts`) e satisfação (`src/components/settings/__tests__/CSATAutoConfig.test.tsx`); [CONSTRUÍDO, SEM TESTE] para mensagem de boas-vindas (`src/hooks/system/useUserSettings.ts:26`) e filas (`src/hooks/admin/useSupervisorQueue.ts:136`) | — |
| Whatcrm (app de WhatsApp) | Zapp V2 (BX-11) | — | desligar depois do ZA-04 | plano 13 BX-11 |
| Formulários do CRM / botão do site | Singu (site Promo_Brindes_V1) → `lead.criado` | P01 | [A CONSTRUIR] (o evento não existe) | idem |
| Bots Lia, Maria, Ale, LogiPromo, Bot Gravação, Bot Sentinela, MANUS, Claude | **Fator X** (D13, D27) | — | [PARCIAL]: a plataforma de agentes existe (`src/services/agentRoutingService.ts:18`, origens bitrix24/whatsapp); nenhum desses bots tem cadastro (0 ocorrências de Lia/Maria/LogiPromo) | — |
| CoPilot / Call Followup Bot (IA da ligação) | Hello (análise da ligação) | — | [CONSTRUÍDO, SEM TESTE] (funções `analyze-call` e `extract-crm-fields`) | `supabase/functions/` do Hello |
| Agenda de máquinas (50 recursos) | **Fast** | P31–P33 | [PARCIAL]: tem cadastro de máquina por técnica (`supabase/migrations/20251212212803_e2782029….sql:12`) e serviço com máquina e **data** (`:30 scheduled_date DATE`); não tem reserva por horário nem o cadastro dessas 50 | — |
| Calendários "DATA LIMITE - ENTREGA/ENVIO" | Champions (prazo do pedido) / Loggi (data-limite de despacho, V6 A-12) | P34–P35 | NÃO VERIFICADO | — |
| Lista "Controle de Vale Mensal" | DP V3 + Finance (D26) | — | [PARCIAL]: tabelas de vale e adiantamento no DP (`supabase/migrations/20260306004825_….sql:22`, `20260520120947_….sql:20`); pedido pelo bot do Fator X: [A CONSTRUIR] | — |
| Processo "Solicitação de Contratação" | DP V3 (vagas) | — | [PARCIAL] (`supabase/migrations/20260402112748_….sql:3` vagas; o fluxo de pedido com aprovação: NÃO VERIFICADO) | — |
| Processo "Deixar Aprovação" (ausência) | DP V3 (férias) + evento `funcionario.ausencia` | — | [PARCIAL] (`supabase/migrations/20251216170845_….sql:17` férias) | — |
| Relatório de Despesas / Viagem / Pedido de Compra / Solicitações Gerais | Finance (despesa) / Supply (compra interna) | — | [A CONSTRUIR] (não há tabela de despesa ou reembolso no Finance) | — |
| Drive: Danfe | Finance (arquivo da NF) | P36 | NÃO VERIFICADO | — |
| Drive: gravações e e-mails | Hello (`supabase/functions/cleanup-recordings`) / Zapp | — | [PARCIAL] | — |
| Modelos de documento Fatura e Cotação | Gifts (PDF da proposta) / Finance (fatura) | P10, P36 | NÃO VERIFICADO (Gifts tem `quote-sync`, `quote-followup-reminders`; função de PDF não localizada pelo nome) | — |
| Webhook 4482/4484 (consulta CNPJá/Sintegra no cadastro) | **Singu** | P01–P02 | [A CONSTRUIR] (nenhuma função do Singu chama CNPJá ou BrasilAPI; `enrich-contacts` não cita CNPJ) | — |
| Webhook 4486 (data e autor da última alteração) | Singu | — | NÃO VERIFICADO (provável `updated_at`) | — |
| Webhook 4488 (rodízio troca o dono dos contatos) | **Singu** | P02, P45 | [CONSTRUÍDO, SEM TESTE] (`supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` `rodizio_closer_rotacionar_cliente`; tela `src/app/AppRoutes.tsx:196`) | — |
| Webhook 4492/4494/4496 (trocar motorista, cancelar, taxa de urgência) | **Lalamove V2** | P26–P27 | [CONSTRUÍDO] para cancelar (`supabase/functions/lalamove-api/index.ts:1000`; teste `supabase/functions/lalamove-gateway/route.test.ts:64`); [CONSTRUÍDO, SEM TESTE] para taxa (`:426`) e troca de motorista (`:439-451`), com motivos em `src/lib/lalamoveReasons` | — |
| Webhook 4536 (dados da empresa no negócio; entrega em CNPJ diferente) | **Champions** lendo o Singu (CH-06) | P13–P15 | [A CONSTRUIR] (0 ocorrências de endereço de entrega, razão social ou IE no pedido) | — |
| Webhook 4542/4544 (grupo do produto) | Gifts (atributo do produto) → Champions (item) | P07, P18 | [A CONSTRUIR] ("pronta entrega" só aparece como texto do assistente, `src/lib/assistant/__tests__/buildReason.test.ts:67`) | — |
| Webhook 4582 (fornecedor principal e secundários do produto) | Supply / Gifts | P21 | [PARCIAL] (`src/hooks/useProdutoFornecedores.ts:10`: a tabela `produto_fornecedores` tem 0 linhas e está "em extinção") | — |
| Webhook 4608/4612 (fornecedores pela técnica de gravação; fotos do SKU) | **Supply** | P21, gravação terceirizada | [A CONSTRUIR] (não há vínculo fornecedor ↔ técnica) | — |
| Webhook 4744/4746 (distribuição por filial; devolução à matriz) | **Estoki** | P34 | [PARCIAL] (armazéns `supabase/migrations/20260520120000_create_cadastros_tables.sql:27`; filial por sessão `src/contexts/TenantContext.tsx:16`; distribuição e devolução: não localizado) | — |
| Webhook 4758 (ranking de transportadoras) | **Loggi** | P26, P35 | [CONSTRUÍDO] (`supabase/migrations/20260519122701_….sql:52` `update_carrier_ranking()` + `src/hooks/logistics/useCarrierRankings.test.ts`) | — |
| Webhook 4764/4766 (validar chave PIX do fornecedor) | **Finance** (Supply guarda a chave) | P23 | [A CONSTRUIR] (Supply: só a coluna `fornecedores.pix`, `supabase/migrations/20260317000844_….sql:76`; Finance valida só o formato da chave, `src/components/asaas/TransferenciaPixDialog.tsx:66`); o fluxo n8n de hoje: [DEFEITO] (UPDATE sem filtro) | — |
| Webhook 4600 (fornecedores do produto na Cotação Comercial) | Supply | P07 | NÃO VERIFICADO (fluxo não encontrado) | — |

## 4. Regras de negócio escondidas nas automações (texto pronto para colar)

1. **Onde entra:** Parte 8.3, item 3 (e decisão TG-01).
   > "No Bitrix, as tarefas avulsas são a ferramenta diária de delegação da diretoria e das coordenações (107 tarefas entre out e dez/2026). Toda tarefa tem responsável e prazo, muitas têm checklist, a atrasada fica marcada e quase todas fecham no mesmo dia. Precisa de casa no ecossistema novo antes do desligamento. O Task Gifts não serve: o dono o definiu como gamificação, não como tarefas."
2. **Onde entra:** Parte 8.5 (linha "O que ainda se mexe") e decisão D8.
   > "Os ~17 leads por dia do Bitrix **não são clientes novos**: o Bitrix cria um lead para cada ligação de número desconhecido. Desde 01/11 foram 473 de 474, criados por quem ligou (vendas 246, financeiro 142, logística 59, compras 20), todos parados em 'Não designado'. O Hello só deve emitir `lead.criado` para ligação **de entrada** de número que o Singu não conhece; ligação de saída para fornecedor ou transportadora não é lead."
3. **Onde entra:** Parte 8.2, linha "Lead, telefonia, e-mail, Canal Aberto, Whatcrm".
   > "Canal Aberto do WhatsApp (Whatcrm) parado desde 18/03/2026 (1.217 leads no total). E-mail virou lead até 25/11/2026 (5.385 no total). A telefonia segue ativa: 1.768 ligações desde 01/11, 914 gravadas."
4. **Onde entra:** Parte 4 (Financeiro), P23.
   > "Pagamento por PIX a fornecedor só sai para chave já validada. Chave nova ou diferente da cadastrada fica 'bloqueada' até alguém validar. O sistema registra quem validou e de qual departamento, e avisa o Financeiro (Bitrix: BizProc 4764/4766 + fluxo n8n 'PIX - Validacao')."
5. **Onde entra:** P07/P18 (Gifts e Champions).
   > "Todo item tem um grupo que define o caminho dele: FABRICADO-PERSONALIZADO, FABRICADO-LISO ou PRONTA ENTREGA-LISO. O grupo vem do cadastro do produto (Bitrix: BizProc 4542/4544 + fluxo 'Classificar Grupo Produto')."
6. **Onde entra:** P21 (Supply) e gravação terceirizada.
   > "Compras escolhe o gravador terceirizado pela técnica: o sistema lista as empresas que fazem aquela técnica e traz as fotos do SKU (BizProc 4608/4612). Cada produto tem um fornecedor principal e fornecedores secundários (BizProc 4582)."
7. **Onde entra:** P13–P15 (Champions).
   > "Ao criar o pedido, razão social, IE e endereço vêm do cadastro da empresa. Se a entrega é em outro CNPJ, o endereço de entrega vem desse outro CNPJ (BizProc 4536)."
8. **Onde entra:** P01–P02 (Singu).
   > "Ao cadastrar cliente, fornecedor ou transportadora pelo CNPJ, o sistema consulta CNPJá e Sintegra e preenche a ficha. Também registra a data e o autor da última alteração (BizProc 4482/4484/4486)."
9. **Onde entra:** P34 (Estoki).
   > "O estoque se divide por filial: a quantidade é distribuída da matriz para as filiais, e a sobra da filial volta para a matriz (BizProc 4744/4746)."
10. **Onde entra:** P31–P33 (Fast).
    > "O parque de máquinas que o dono cadastrou no Bitrix tem 50 estações em 15 tipos (silk têxtil 9, silk vinílico plano 3, silk rotativo 5, fiber laser 4, laser CO2 2, laser UV 1, tampografia 4, prensa térmica 11, corte de mídia 3, aplicação DTF-UV 4, sublimação de caneca 2, hot stamping 1, silk decalque 1, além de fornos). O Fast precisa desse cadastro e da reserva por horário de máquina."
11. **Onde entra:** P34–P35.
    > "O dono desenhou dois calendários da empresa: 'Data-limite de entrega' e 'Data-limite de envio' dos pedidos. No sistema novo, isso é o painel de prazos do pedido (Champions) e do despacho (Loggi)."
12. **Onde entra:** Parte 4 (RH/DP).
    > "Processos de RH no Bitrix: pedido de contratação de colaborador, pedido de ausência/licença com aprovação do chefe, viagem a trabalho e relatório de despesas com recibos. São regras de aprovação que o DP V3 e o Finance precisam ter (hoje com 0 a 2 registros no Bitrix)."
13. **Onde entra:** Zapp (Parte 8.2).
    > "Textos do Canal Aberto: boas-vindas 'Bem-vindo ao Canal Aberto da Promo Brindes. Você receberá uma resposta em breve, aguarde.' e encerramento 'Obrigado por fazer negócios conosco.'. A fila é só o Diretor (gestor distribui), como pede a RN-06."

## 5. Automações que contradizem regras do dono (vale o dono)

| # | Automação no Bitrix / n8n | Regra do dono | Consequência |
|---|---|---|---|
| D1 | A ligação de qualquer setor cria lead no nome de quem ligou (financeiro, logística) | RN-06: lead que chega é distribuído na mão pelo gestor comercial, numa fila única; D8: telefonia gera lead para o Champions deduplicar | Não copiar. O Hello filtra (só entrada e só número desconhecido) e manda para a fila do gestor |
| D2 | Os 21 webhooks Bitrix → n8n aceitam chamada sem credencial ("No credentials required") e há token do Bitrix e do CNPJá escrito nos nós | Padrão HMAC `x-webhook-signature` + `x-timestamp` (README §5.3, linha 138); segredos fora do código (D40) | Já está em N8-01/N8-02. Não herdar o formato |
| D3 | O fluxo "PIX - Validacao" faz 3 `UPDATE` sem filtro em `supplier_pix_keys`: cada pagamento marca todas as chaves como validadas ou em validação | "Compras só paga fornecedor com autorização do Financeiro"; visões separadas contra fraude (README §4.1; V6 A-15) | [DEFEITO] ativo no motor de hoje. Lido pelo conector, não executado |
| D4 | O manual 8.2 diz "Tarefas do Bitrix → Task Gifts V2 (provável)" | Plano 14: Task Gifts "**não** é tarefas"; tarefa de robô vira pendência no app dono | Corrigir a linha do manual. A tarefa avulsa humana continua sem casa (item 4.1) |
| D5 | O manual 8.5 diz que o único fluxo vivo é a entrada de leads | (fato) Tarefas, telefonia, e-mail e os robôs de lead estão rodando hoje | Corrigir a 8.5 |
| D6 | Fluxo "Buscar Fornecedores Compras Gravação": o passo "Limpa Campo" grava na SPA 2018 com o número de um cartão da 2212 | — | [DEFEITO] do motor de hoje; não copiar |

## 6. Itens mortos (só a lista, sem proposta de apagar)

- **Grupos:** "Fluxo de Gravação (teste)" e "SCRIPT PROSPECÇÃO". Outros 21 grupos "TIME \|" e de vendedor não têm nenhuma tarefa visível.
- **Tarefas recorrentes** do usuário "Comprovantes": 3 modelos parados desde 10/2024, com 158 tarefas pendentes.
- **Campos de tarefa** `UF_TEST` e `UF_TEST_MEGA`.
- **Listas:** "0" (68), "ESTADOS" (2 itens), "Controle de Vale Mensal" (0). Processos 64 "Atualizar dados" e 66 "SERVIÇO - GRAVAÇÃO - SERIGRAFIA" (0 itens). Os 5 processos-modelo de 2019 têm 0 a 2 itens.
- **RPA:** 2 fluxos "Novo fluxo de trabalho".
- **Agenda:** 50 recursos com só 8 reservas de teste (2025). 2 recursos de calendário sem reserva. 5 calendários da empresa com 1 evento.
- **Formulários:** 17 (3 repetidos "Informações de contato com comentário"); 8 leads na vida toda. Botão do site de 2019.
- **Modelo de documento** "Teste" (12).
- **Áreas digitais** "Estoque Triagem - Excluir" e "Automação - Agentes IA" (0 SPAs).
- **Linhas:** "Whatsapp - Ligações" (0 ligações); linha de Logística com registro 403. Linhas Whatcrm 46 e 48 (1 e 0 leads).
- **Bots** "Whatcrm Template (Dev)" e "Bot API 213624".
- **BizProc 4624** (endereço "seu n8n"). Processo 1306 do Lalamove travado desde 11/03/2026.
- **Pasta do Drive** "Arquivos Temporários N8N" (vazia). O armazenamento 9718, citado em 6 BizProc de disco, não existe mais.

## Alertas de segurança (sem valores copiados)

- `voximplant.sip.get` devolve **login e senha SIP das 5 linhas** em texto aberto. Como o servidor MCP do Bitrix não pede autenticação (8.5), qualquer pessoa com o endereço consegue ler. Recomenda-se trocar as senhas na Fale Fácil e fechar o MCP.
- `calendar.section.get` devolve links de exportação assinados. `crm.documentgenerator.template.list` devolve link de download com token. Os dois foram removidos dos arquivos salvos.
- Os tokens do Bitrix, do CNPJá e do Sintegra estão escritos nos nós dos fluxos n8n listados em 2.5 (só os nomes dos nós foram registrados no mapa).
