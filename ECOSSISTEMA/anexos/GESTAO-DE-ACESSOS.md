# Anexo — Gestão de acessos no estilo Bitrix24, melhorado (quem vê e quem faz o quê em todos os sistemas)

> Pedido do dono (06/12/2026): "eu gosto muito do modelo de gestão de acessos que o Bitrix possui em relação ao que o usuário vai acessar no sistema ou não, faça também uma pesquisa exaustiva sobre esse tema".
> Só leitura. Fontes: (1) documentação oficial do Bitrix24 (helpdesk.bitrix24.com, apidocs.bitrix24.com, training.bitrix24.com), lida em 06/12/2026; (2) API REST do portal Promo pelo MCP "BITRIX24 - MCP - FULL", **só métodos de leitura** (`department.get`, `user.get`, `crm.type.list`, `crm.automatedsolution.list`, `sonet_group.get`, `crm.category.list`, `main.eventlog.list`), em 06/12/2026 ~22 h; (3) `git -C ~/projetos/<Repo> grep/show origin/main` nos 14 repositórios. Nenhum dado foi criado, alterado ou apagado em lugar nenhum. O navegador do Bitrix **não** foi usado (outro agente está nele).
> Dados pessoais: só nome e cargo, como pedido. Nenhum e-mail, telefone ou documento foi copiado para cá.
> Marcas: **[CONSTRUÍDO]**, **[CONSTRUÍDO, SEM TESTE]**, **[PARCIAL]**, **[A CONSTRUIR]**, **[DEFEITO]**; risco é escrito por extenso (**Risco:**), não é marca. Sem evidência = **NÃO VERIFICADO** + motivo. "Proposta" = ainda não é regra do dono.
> Liga com: `02-FONTES-DA-VERDADE.md` (identidade e acesso = DP V3, plano-D36), `05-COLABORADORES.md` (RN-19, RN-30, RN-36), `anexos/AUTOMACAO-POR-ETAPA.md` (robôs e travas), `anexos/TAREFAS-KANBAN-CALENDARIO.md` §2.4.6, `anexos/PLANO-REPLICACAO-BITRIX.md` RB-160/RB-161, `10-DECISOES-E-GLOSSARIO.md` (DD-33, DD-43).

---

## 0. Em uma página

**O que o Bitrix faz de bom, em uma frase:** cada pessoa recebe **papéis**; cada papel diz, **para cada tipo de cartão, cada funil e cada etapa**, **que ação** a pessoa pode fazer (ler, criar, editar, excluir, mover, exportar…) e **em quais cartões** — só os dela, os do departamento dela, os do departamento e subdepartamentos, os "abertos" ou todos. O "departamento" e o "chefe" vêm da estrutura da empresa, então quando alguém muda de time o acesso acompanha.

**O que vamos copiar e o que vamos melhorar (proposta):**

1. **Copiar o desenho da matriz**: papel × sistema × tipo de cartão × funil × etapa × ação × nível (nenhum / próprio / departamento / departamento e subdepartamentos / abertos / todos). É o que o dono gosta e é o que resolve o dia a dia: o vendedor vê a carteira dele, a coordenadora vê o time, a diretoria vê tudo, e a triagem só mexe na etapa da triagem.
2. **Uma matriz só para os 14 sistemas**, editada numa tela única dentro do **DP V3** ("Central de Acessos"). No Bitrix são telas separadas (CRM, cada Automação Inteligente, Tarefas, Drive, Listas), que não conversam.
3. **O DP V3 manda; os sistemas obedecem.** Pessoa, cargo, departamento, chefe e papéis nascem no DP V3; os eventos `acesso.provisionar`, `acesso.alterado` e `acesso.revogar` chegam a cada sistema, que aplica sozinho. Desligou no DP = sem acesso em todos os sistemas em minutos (RN-19), sem ninguém lembrar de ir em 14 telas.
4. **Cada sistema aplica em três camadas, todas lendo a mesma matriz:** (a) **banco** (RLS: a linha nem chega para quem não pode ver); (b) **tela** (menu, botões e colunas do kanban só aparecem para quem pode); (c) **robôs e travas** do `anexos/AUTOMACAO-POR-ETAPA.md` (quem arrasta para "Pagar" precisa ter a ação "mover para Pagar" e a alçada do valor).
5. **Melhorias sobre o Bitrix:** "negar" explícito para dados sensíveis (no Bitrix o papel mais permissivo sempre vence); acesso **com prazo** (substituto de férias perde o acesso sozinho na volta); **campo sensível** escondido por regra (salário, chave PIX, custo, margem), não só campo personalizado; **exportar desligado** para todos (regra "nenhuma informação sai do sistema"); **admin técnico sem dados de negócio**; **revisão mensal** "quem tem acesso a quê" confirmada pelo chefe; **robô com identidade própria**; **conta compartilhada proibida**.
6. **Tudo registrado sem poder apagar (RN-36):** quem deu, quem tirou, quem tentou ver e foi barrado, quem abriu dado sensível, cada login.
7. **Reaproveitar, não construir duas vezes:** um componente `promo-acessos` (mesmo modelo do `promo-tarefas` da DD-88: cópia versionada em cada sistema) com as tabelas, a função de checagem do banco, o gancho de tela e a tela da matriz. A base é o melhor código que já existe nos repositórios (§3.3).
8. **O que o portal mostra hoje (06/12) e já pede ação**, sem esperar sistema novo: 2 contas ativas no departamento "Ex-Colaboradores", 12 contas ativas paradas há mais de 90 dias (2 nunca entraram), 8 contas genéricas ou de robô, 1 consultor externo cadastrado como funcionário, 9 departamentos sem chefe (inclusive Comercial, Compras, Estoque, TI e RH), e **todas as integrações entram como o usuário do Diretor** (§2).

**Decisões que só o dono pode tomar** estão na §6 (são 5).

---

## 1. Como o Bitrix24 decide quem vê o quê (pesquisa)

### 1.1 A ideia central em 5 peças

| Peça | O que é | Exemplo na Promo | Por que existe (o que resolve no dia a dia) |
|---|---|---|---|
| **Quem** (código de acesso) | Um grupo de pessoas definido por uma regra: uma pessoa, um departamento, um departamento com subdepartamentos, os membros de um grupo, "a pessoa e os chefes dela" | `D82` = Gravação; `DR82` = Gravação + Serigrafia, Laser, Tampografia, DTF | Dar acesso **a uma regra**, não a nomes: entra um técnico novo na Laser e ele já herda o que a Gravação pode |
| **Papel** | Um pacote de permissões com nome ("Vendedor", "Coordenação de Compras") | Papel "Closer" atribuído a `D48` | Configurar uma vez e reutilizar; trocar a regra de 10 vendedores mexendo num lugar só |
| **Onde** | Tipo de cartão (lead, negócio, contato, empresa, cada Automação Inteligente), **funil** e **etapa** | SPA "Contas a Pagar \| Diário", funil X, etapa "Pagar" | A mesma pessoa pode ver o pedido inteiro e só poder mexer na etapa que é dela |
| **Ação** | Ler, Adicionar, Editar, Editar quando observador, Excluir, Exportar, Importar, Formulário próprio, Robôs, Valor nas colunas do kanban, **Mover para etapa**, Histórico | "Mover para etapa" só até "Aguardando aprovação" | Separar ver de mexer, mexer de apagar, e apagar de levar embora (exportar) |
| **Nível** | Em **quais cartões** a ação vale | "Só os próprios", "do departamento", "do departamento e subdepartamentos", "das equipes", "disponíveis para todos (abertos)", "todos" | O vendedor vê a carteira dele; a coordenadora vê a do time; a diretoria vê tudo |

Os códigos de acesso oficiais (método REST `user.access`, apidocs.bitrix24.com/api-reference/common/users/user-access.html):

| Código | Significa | Para que serve |
|---|---|---|
| `U<id>` | uma pessoa | exceção pontual (evitar: amarra o acesso a um nome) |
| `D<id>` | membros de um departamento | regra do time |
| `DR<id>` | departamento **e todos os subdepartamentos** | regra da área (Gravação inteira) |
| `IU<id>` | a pessoa **e os chefes dela** | "o chefe vê o que o subordinado vê" |
| `SG<id>_A` / `_E` / `_K` | dono / dono + moderadores / todos os membros de um grupo ou projeto | times que cruzam departamentos |
| `G<id>` / `AU` | grupo de usuários do sistema / todos os autenticados | regras gerais |
| `CR` | o autor do item | "quem criou pode editar o seu" |

Por dentro (training.bitrix24.com, módulo `main/access`): **papel** = ligação entre códigos de acesso e permissões; permissões podem ser **hierárquicas** (ligar a filha exige a mãe; desligar a mãe desliga as filhas); cada **ação** tem uma **regra** que um "controlador" avalia (`can()` / `check()`), olhando o usuário (é admin? departamentos? subordinados?) e o item. **Quem tem vários papéis acumula as permissões de todos.**

### 1.2 CRM (negócios, leads, contatos, empresas, orçamentos, faturas, SPA)

Fonte: helpdesk.bitrix24.com/open/1332384 e /open/14758402.

- **Onde se configura:** CRM > Mais > Configurações > Permissões de acesso do CRM. Só o administrador ou quem recebeu a permissão "Editar configurações do CRM".
- **Papéis padrão:** "Administrador" (tudo) e "Funcionário" (vê, cria e edita os próprios). Botões: adicionar papel, **clonar papel** (copia tudo e você ajusta), mostrar/esconder papéis, marcar/desmarcar tudo.
- **A quem se atribui:** pessoas, **departamentos**, **equipes** (com subequipes), grupos de usuários, **"papéis" da estrutura (chefes de departamento ou de equipe)**, projetos (todos os membros ou um papel do projeto). Há um seletor **"Todos os funcionários"** para conferir que papéis e permissões uma pessoa tem — é o "ver como fulano".
- **Entidades configuráveis:** contatos, fornecedores e contatos de fornecedor, empresas, leads, **negócios em vários funis (cada funil separado)**, orçamentos, faturas, cada SPA, plano de vendas, exceções, análise de fala por IA e roteiros, vendas recorrentes, histórico, preferências do CRM.
- **Ações sobre cartões:** Ler; Adicionar (atenção: sem "Ler" a pessoa cria e não vê o que criou); Editar; **Editar quando observador**; Excluir; Exportar; Importar; Permitir formulário próprio; Regras de automação (robôs); **Valor nas etapas do kanban** (mostrar ou esconder a soma em dinheiro de cada coluna); **Mover para etapa** (para qualquer etapa ou só para algumas).
- **Ações de configuração (o "admin parcial" do CRM):** gerenciar funis, gerenciar etapas, gerenciar campos, excluir campos, gerenciar layout do formulário, gerenciar fluxos (BizProc), gerenciar Automações Inteligentes, editar preferências do CRM.
- **Níveis (rótulos oficiais em inglês, tradução nossa):** "Available for this role" (liberado/bloqueado para o papel); "Only their own items" (só os próprios); "Items of their department" (do departamento); "Items of their subdepartment" (do departamento e subdepartamentos); "Items of their teams" / "…and subteams" (das equipes); "Items available to everyone" (os **abertos**); "All items of all employees" (todos). Nas versões antigas e no Bitrix instalado os mesmos níveis aparecem como "Nenhum / Pessoal / Pessoal e departamento / Pessoal, departamento e subdepartamentos / Todos abertos / Todos". **Rótulo exato em PT-BR da tela do portal Promo: NÃO VERIFICADO** (o navegador não foi usado; ver §2.6, encaixe das telas).
- **Por etapa:** em leads, negócios, faturas e SPAs com etapas, cada etapa começa em **"Herdar"** (segue a regra geral do tipo de cartão) e pode receber valor próprio. Exemplo oficial: "todos veem os leads da 1ª etapa; nas etapas seguintes, só os próprios". "Editar quando observador" e "Valor no kanban" também podem ser por etapa.
- **Vários papéis:** **vale o nível mais alto** entre eles. Não existe "negar" que vença um "permitir" de outro papel.
- **"Abertos":** cada cartão tem a marca "disponível para todos". O nível "abertos" deixa ver os cartões que não são da pessoa, mas foram marcados como abertos. No portal Promo **todas as SPAs nascem com essa marca ligada** (§2.3).
- **Campo restrito:** só campos **personalizados** podem ser marcados "visível só para usuários selecionados" (pessoas e departamentos). O administrador vê sempre. Campo restrito some também do documento gerado para quem não tem acesso; se for obrigatório, só quem vê precisa preencher (helpdesk /open/17232604). Separado disso, **layouts de formulário** podem ser atribuídos por departamento (mostra só os campos que o time usa, mas **não protege** o dado — a pessoa pode trocar de layout).
- **Boas práticas oficiais** (helpdesk /open/14758402): atribuir de cima para baixo (departamentos principais, depois subdepartamentos); **um papel por subdepartamento**; evitar a opção "todos os funcionários do departamento e subdepartamentos" e o papel "funcionário e superiores" (gera conflito para chefes); usar "Herdar" sempre que a etapa segue a regra geral, porque **papéis demais deixam o CRM lento**; **depois de mudar alguém de departamento, é preciso salvar de novo os cartões dele** para as permissões serem recalculadas.

### 1.3 Automações Inteligentes de Processos (SPA)

Fonte: helpdesk.bitrix24.com/open/24127540.

- **Camada própria, separada do CRM:** mexer nos papéis de uma Automação Inteligente **não afeta** os papéis do CRM.
- Três alturas de configuração: a **solução inteira**, **todas as SPAs da solução** (aparece a lista com todos os funis), ou **cada SPA e cada funil** separadamente (SPA com vários funis = configurar funil por funil).
- **Duas permissões delegáveis** (o admin parcial da área): "Editar automações inteligentes" (criar soluções e ligar SPAs) e "Editar configurações" (configurar as permissões).
- Ações: Ler, Adicionar, Editar, Excluir, Exportar, Importar, Formulário próprio, Robôs (só aparece se a SPA usa robôs), Valor no kanban (só se usa kanban), **Mover para etapa** (qualquer ou só algumas), **Histórico** (esconde a aba Histórico), **Pode editar preferências**.
- Níveis: Acesso; Itens do usuário; Itens do departamento do usuário; Itens do departamento e subdepartamentos; Itens marcados "disponível para todos"; Todos; **Herdar** (só nas etapas).
- Papel novo nasce **sem nenhuma permissão** (é preciso dar, não tirar). Vários papéis: vale o de mais permissão.

### 1.4 Estrutura da empresa (departamentos e chefes)

Fontes: apidocs.bitrix24.com/api-reference/departments; helpdesk (estrutura, tarefas de supervisão, relatórios).

- Cada departamento tem **um chefe** (campo `UF_HEAD`), pode ter **vice** e funcionários. Departamentos formam árvore (pai/filho).
- **O que o chefe ganha automaticamente:** aba **"Supervisionando"** nas Tarefas (vê as tarefas dos subordinados e edita as que eles criaram); recebe os **relatórios de trabalho** do time. **Sem chefe cadastrado, o relatório sobe para o chefe do departamento de cima.**
- O papel de Tarefas **"Supervisor"** é dado **sozinho** a quem é chefe na estrutura.
- Quem pode **editar a estrutura** tem nível próprio: empresa inteira / próprio departamento e subdepartamentos / próprio departamento / negar.
- **Por que isso importa:** os níveis "do departamento" e "do departamento e subdepartamentos" do CRM e das SPAs, e o código `IU` ("a pessoa e os chefes"), **dependem de a estrutura estar certa**. Estrutura errada = acesso errado em tudo.

### 1.5 Tarefas e projetos

Fonte: helpdesk.bitrix24.com/open/11734228; /open/1353474; /open/25990819.

- **Papéis padrão de Tarefas:** "Acesso total" (por padrão só o admin; delegável), "Supervisor" (chefes de departamento: gerenciam as tarefas do departamento, **sem** mexer em papéis), "Gerente" (todos os funcionários: veem só as próprias).
- **Permissões de Tarefas:** como responsável — editar, delegar, adicionar participante, trocar responsável, editar checklist; como criador — editar tarefa concluída, excluir; **no próprio departamento** — atribuir a colegas, atribuir ao chefe, **ver todas**, editar, editar concluídas, excluir; **em outros departamentos** — as mesmas seis; gerais — exportar, importar; **modelos** — criar, ver/editar do próprio e de outros departamentos, excluir; e quem pode criar **fluxos**, configurar **robôs** (por padrão qualquer um; pode restringir) e mudar as próprias **permissões** (delegável).
- **Grupos de trabalho e projetos:** quatro alturas — **dono**, **dono + moderadores**, **todos os membros**, **todos os usuários do portal** — escolhidas **por ferramenta** do grupo (tarefas, feed, drive, calendário, base de conhecimento) e para "quem pode convidar". Feed pode ter pré-moderação. No projeto, só o dono configura; o dono nomeia moderadores.

### 1.6 Drive

Fonte: helpdesk.bitrix24.com/open/1332433 e correlatos.

- Níveis por pasta ou arquivo: **Ler**, **Adicionar**, **Editar** (tudo menos configurações e permissões), **Compartilhar**, **Acesso total**. Drive de grupo: dono = total; moderadores e membros = editar.
- **Limite importante:** quem pode ler **pode baixar** (não dá para bloquear download).
- Permissões por arquivo ou pasta dependem do plano; ao **rebaixar o plano**, funcionários podem perder acesso.

### 1.7 Listas e processos de usuário (BizProc em listas)

- Só o administrador cria listas; as permissões são definidas **na criação**. Ligar "Processos" numa lista **não tem volta**.
- Itens de processo são visíveis a todos; **quem pode iniciar** cada processo é configurado à parte ("Início do processo"). O administrador acessa os processos mesmo sem permissão na lista.
- **Detalhe por modelo de processo** ("quem pode iniciar o modelo X"): **NÃO VERIFICADO** (a documentação lida não descreve; conferir na tela do designer de processos).

### 1.8 Administradores e "admin parcial"

- **Administrador = tudo**, inclusive dar e tirar admin de outros e ver todos os campos restritos. A própria Bitrix pede para dar admin só a quem entende a ferramenta e **nunca** a usuário externo (ele pode remover funcionários).
- **Admin parcial** no Bitrix não é um tipo de usuário: é **delegar a permissão de configurar uma seção** — "Editar configurações do CRM" (funis, etapas, campos, fluxos), "Editar automações inteligentes" / "Editar configurações" nas SPAs, "Permissões de acesso" em Tarefas, e o mesmo padrão em E-mail, Formulários do CRM, Estoque, BI Builder e Documentos do CRM. Assim a coordenadora de Compras pode mexer nos funis e robôs de Compras sem ser dona do portal.

### 1.9 Pessoas de fora

- **Extranet** (grupos e projetos externos): usuário autenticado que só vê o grupo em que está; só aparece para administradores e para quem está no mesmo grupo; não acessa dados internos.
- **Convidados de "collab"** (formato mais novo): só veem chat, tarefas, arquivos e calendário daquele espaço; **não contam** como usuário do plano.
- Projetos, grupos e collabs estão sendo unificados num formato só ("Projetos"); regras antigas de extranet podem ter mudado (aviso do próprio helpdesk).

### 1.10 Menu: o usuário só vê o que pode

- O administrador pode **desligar ferramentas inteiras** (Configurações > Ferramentas): some do menu e **fica bloqueada** para todos.
- O administrador monta o menu e usa **"Definir meu menu para todos"** (para todos ou só para os novos).
- Para CRM, Tarefas, Empresa e Automação, além de desligar a ferramenta, dá para **restringir por permissões da seção**. Seção sem permissão de leitura mostra o aviso de acesso negado; se o item some sozinho do menu de cada pessoa: **NÃO VERIFICADO** (depende da tela; ver encaixe §2.6).
- **Por que isso importa:** tela limpa (cada time vê só as suas ferramentas) e menos risco de alguém entrar onde não deve. Mas **esconder do menu não é proteção**: a proteção de verdade é a permissão.

### 1.11 Auditoria

- **Registro de eventos** (Configurações > Segurança): logins, pedidos de troca de senha e operações do sistema, com IP; filtros salvos; **só administradores**. Eventos disponíveis dependem do plano.
- **Histórico de login:** o admin vê de todos, cada um vê o seu; guardado **180 dias**; no app mostra dispositivo, sistema, navegador e cidade (plano Enterprise, segundo uma página do helpdesk).
- **API:** `main.eventlog.get`, `main.eventlog.list`, `main.eventlog.tail` (REST 3.0, só admin). **Integrações por REST aparecem como login do usuário dono da integração.**
- **Por cartão:** aba **Histórico** (controlada pela ação "Histórico") e **lixeira** (cartão excluído pode voltar).

### 1.12 Onde o Bitrix é fraco (o que vamos melhorar)

| # | Limite do Bitrix | Efeito no dia a dia | Como fica no nosso desenho (§4) |
|---|---|---|---|
| L1 | **Vale o papel mais permissivo**; não existe "negar" | Dar um papel extra para uma tarefa pontual abre tudo o que esse papel abre | "Negar" explícito para dados sensíveis vence qualquer "permitir" |
| L2 | Cada seção tem a **sua tela** de permissões (CRM, cada SPA, Tarefas, Drive, Listas) | Ninguém consegue responder "o que a Larissa pode fazer?" num lugar só | Uma matriz para os 14 sistemas + "ver como fulano" |
| L3 | **Papéis do CRM não saem pela API** (verificado no portal: busca por "role" na REST só acha `landing.role.*`, que é do construtor de sites) | Não dá para versionar, comparar nem auditar a configuração por fora | Matriz em tabela, com versão e histórico de cada mudança |
| L4 | Mudou de departamento = **salvar os cartões de novo** para recalcular | Vendedor transferido continua vendo a carteira antiga até alguém lembrar | O nível "departamento" é calculado na hora, pelo departamento **atual** do responsável |
| L5 | Campo restrito **só para campo personalizado**; admin vê tudo | Salário, chave PIX, custo e margem não ficam protegidos de verdade | Campo sensível por regra, em qualquer campo; admin técnico **não** vê dado de negócio |
| L6 | Quem lê **pode baixar** arquivo; "Exportar" é só mais uma caixinha | Dado sai do sistema por planilha ou download | Exportar desligado por padrão para todos (regra 8 do dono) |
| L7 | Sem **prazo** no acesso | Substituto de férias fica com o acesso para sempre | Toda atribuição pode ter início e fim; vence sozinha |
| L8 | Sem **revisão periódica** nem segunda aprovação | Acesso acumula com o tempo | Revisão mensal pelo chefe; dar papel de admin ou de pagamento exige segunda pessoa |
| L9 | **Integração entra como um usuário** (no portal Promo, como o Diretor — §2.5) | Robô com o poder do dono; no log não se distingue robô de pessoa | Cada robô e integração com identidade e papel próprios |
| L10 | Papéis demais deixam o CRM **lento** | Tendência a simplificar demais | Permissão compilada uma vez por pessoa e guardada pronta (§4.5) |

---

## 2. O que o portal Promo tem hoje (API do Bitrix, 06/12/2026)

### 2.1 Estrutura da empresa: 27 departamentos

Fonte: `department.get` (27 registros). Chefe = campo `UF_HEAD`; nome e cargo vêm de `user.get`.

| ID | Departamento (pai) | Chefe cadastrado | Contas ativas |
|---|---|---|---|
| 1 | **Promo Brindes** (raiz) | **— nenhum** | 4 (Diretor, 1 de TI, 1 fornecedor de telefonia, 1 chatbot) |
| 68 | Tecnologia e Processos (1) | **— nenhum** (Abner Pereira tem o cargo "Coordenação - Tecnologia e Processos", mas não é chefe na estrutura) | 7 (2 pessoas + 5 contas de robô/genéricas) |
| 48 | Comercial - Closer (1) | **— nenhum** (DD-33: sem coordenador comercial) | 10 (8 executivos de vendas, o Diretor e 1 consultor de vendas que está também em Ex-Colaboradores) |
| 146 | Comercial - SDR (48) | — nenhum | **0** |
| 154 | Comercial - Inteligência de Dados (48) | — nenhum | **0** |
| 12 | Arte - Criação (1) | Heloisa Santos — Coordenação - Arte - Criação | 2 |
| 166 | Arte - Final (1) | Matheus Santos — Coordenação - Arte - Final | 1 |
| 148 | Recursos Humanos (1) | **— nenhum** | 1 (coordenadora financeira) |
| 168 | Departamento Pessoal (148) | — nenhum | 1 (coordenadora financeira) |
| 144 | Compras (1) | **— nenhum** (Amanda Lima tem o cargo "Coordenação - Compras", mas não é chefe na estrutura) | 3 (1 conta genérica "Compras01") |
| 158 | Financeiro - Faturamento e Contas a Receber (1) | Danila Silva — coordenadora financeira (no Bitrix: "Diretora - Financeiro") | 4 (1 conta funcional "Financeiro - Pagamentos") |
| 160 | Financeiro - Contas a Pagar (158) | Danila Silva | 2 |
| 162 | Auditoria, Produtividade e Patrimônio (1) | Danila Silva | 1 |
| 82 | Gravação (1) | Deive Silva — Coordenação - Gravação | 2 |
| 142 / 150 / 152 / 190 | Serigrafia / Laser / Tampografia / DTF (82) | — (herdam da Gravação) | 2 / 3 / **0** / 1 |
| 140 | Manuseio e Embalagem (1) | Ana Maria — Coordenação - Manuseio e Embalagem | 11 |
| 84 | Estoque e Tiragem (1) | **— nenhum** (Thais Oliveira tem o cargo "Coordenação - Triagem", mas não é chefe na estrutura) | 2 |
| 642 | Expedição - Entrada (1) | Gabriel Souza — Coordenação - Expedição - Entrada | 3 (os mesmos 3 da Saída) |
| 88 | Expedição - Saída (1) | Wesley — Coordenação - Expedição | 3 |
| 156 | Logística (1) | Andressa Galvão — Coordenação - Logística | 3 |
| 164 | Manutenção, Conservação e Limpeza (1) | — nenhum | 0 |
| 138 | **Ex-Colaboradores** (1) | — | **2 contas ativas** |
| 574 | Terceirizados - Free Lance (1) | — | 1 (consultor externo, cadastrado como **funcionário**) |
| 646 | [API TEST] Depto Help Desk (1) | — | 0 |

**Leitura para o dono:**
- **9 departamentos com gente e sem chefe** (raiz, TI, Comercial-Closer, RH, DP, Compras, Estoque, e os vazios SDR/Inteligência). No Bitrix, sem chefe, **ninguém** recebe a supervisão de tarefas e os relatórios sobem para a raiz, que também não tem chefe (§1.4). Em três casos a coordenadora **existe pelo cargo**, mas não está marcada como chefe (Compras, Estoque/Triagem, TI). No nosso desenho, **chefe é obrigatório** em todo departamento com gente.
- O Comercial não tem os subdepartamentos SDR e Inteligência ocupados: hoje "nível departamento" no Comercial é "todos os vendedores juntos".
- A coordenadora financeira (no Bitrix: "Diretora - Financeiro") está em 5 departamentos (158, 160, 148, 162, 168) e o Diretor em 2 (raiz e Comercial). Pessoa em vários departamentos acumula o que todos eles podem.
- **"Ex-Colaboradores" é usado como gaveta de desligados**, mas 2 contas ali estão **ativas** (Vitoria — Compras, sem cargo; Leandro — Consultor de Vendas, também no Comercial). Desligar no Bitrix é desativar a conta, não mudar de departamento.

### 2.2 Contas: 58 ativas, 36 inativas, 0 externas

Fonte: `user.get` (filtro ativo / inativo / `USER_TYPE=extranet`).

| Grupo | Quantas | Quais (nome — cargo) | Por que é problema |
|---|---|---|---|
| Pessoas com cargo e departamento | 44 | — | normal |
| **Contas genéricas ou funcionais** (não são uma pessoa) | 3 | "Financeiro - Pagamentos" — Comprovantes; "Compras01" — sem cargo; "Departamento - Tecnologia" — sem cargo | Quem fez o quê fica sem nome; senha compartilhada. Viola "não existe conta compartilhada" (`05-COLABORADORES.md`) |
| **Robôs e integrações** | 5 | "Claude Robô" — Automação (MCP); "Claude Robô (convite antigo, descartar)" — Automação (MCP), **ativo**; "LogPromo" — Boot Logística; "Alê" — Chatbot; "Gabriel - Tecnologia e Gestão" — Prospecção de Empresas | Robô com conta de funcionário recebe os papéis do departamento onde está (TI ou raiz) |
| **Fornecedor/terceiro como funcionário** | 2 | "Suporte Fale Fácil" (fornecedor de telefonia) na raiz; "Gabriel Mattozo" em Terceirizados | Deveriam ser **extranet/convidado**, que só vê o próprio espaço (§1.9). Hoje há **0** usuários extranet |
| **Ativas em "Ex-Colaboradores"** | 2 | Vitoria — (sem cargo); Leandro — Consultor de Vendas | Acesso de quem saiu (RN-19) — **conferir com o dono se ainda trabalham** |
| **Ativas e paradas há mais de 90 dias** (último login antes de 07/09/2026) | 10 | Ana Paula Moraes — Embalador a Mão (último login 09/2024); Alê — Chatbot (11/2025); Eliana Portilio — Embalador a Mão (02/2026); Camila — Técnico Serigrafia (05/2026); Gabriel — Prospecção de Empresas (05/2026); Joabe Soares — Ajudante Carga e Descarga (07/2026); Giselia Guerrazzi — Ajudante Laser (07/2026); Karina Gonçalves e Luciana Souza — Embalador a Mão (08/2026); Tiago — Analista de Logística (08/2026) | Conta esquecida é porta aberta |
| **Ativas e nunca usadas** | 2 | as duas contas "Claude Robô" | idem |

**Identidade (plano-D36, login único Google):** das 58 contas ativas, cerca de **30 usam e-mail Gmail pessoal-genérico** ("…promobrindes@gmail.com") e não o domínio da empresa. O login único Google da empresa exige **uma conta do Google Workspace por pessoa**; essas 30 precisam ganhar conta no domínio antes da troca. (Contagem feita no retorno do `user.get`; nenhum endereço foi copiado para este anexo.)

### 2.3 Automações Inteligentes e SPAs

Fonte: `crm.automatedsolution.list` (19 soluções) e `crm.type.list`.

- **19 Automações Inteligentes**: Compras; Contas a Pagar; Logística; RH | Gestão de Talentos; Artes; Controladoria; "Estoque Triagem - Excluir"; Gravação; Tecnologia | Processos; Expedição; Departamento Pessoal; Limpeza | Copa | Conservação; Manuseio | Embalagem; Contas a Receber; Gestão | Produtividade; Inteligência | Dados; Automação - Agentes IA (vazia); Estoque | Triagem; Compras | 2.0.
- Cada solução tem **a sua tela de permissões** (§1.3): são 19 lugares para configurar, mais o CRM, Tarefas e Drive.
- **Todas as SPAs listadas têm `isSetOpenPermissions = "Y"`**: cada cartão novo nasce **"disponível para todos"**. Quem tem nível "abertos" vê todos os cartões, inclusive em SPAs sensíveis como "Férias", "Remuneração | Variável", "Banco | Talentos", "PIX e Transferências" e "Conciliação | Bancária". **Quem tem de fato nível "abertos" em cada uma: NÃO VERIFICADO** (os papéis não saem pela API — ver L3 e §2.6).
- Já existem no Bitrix três SPAs **sobre acessos** (solução "Tecnologia | Processos"): **Criação | Acessos (1262)** — funis Gmail, Bitrix24, Whaticket, PC, Ponto digital; **Gestão | Acessos (1266)**; **Auditoria | Acessos (1270)** — Computador, Celular corporativo, Aplicações de comunicação. Pelo levantamento anterior (`anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` linhas 807-822) estão **vazias ou abandonadas** (1266 com 2 itens de teste, último em 02/10/2025). É exatamente o processo que o DP V3 vai assumir (RB-160).
- CRM de negócios: 3 funis — "Emissão | Pedido", "Visão 360º | Pedidos", "Pós Venda" (`crm.category.list`).

### 2.4 Grupos de trabalho e projetos: 20, todos marcados como externos

Fonte: `sonet_group.get` (20 registros). Todos são **projetos** "TIME | …" (um por departamento: Comercial Closer, Comercial SDR, Artes Criação, Artes Fechamento O.S., Compras, Compras Logística, Logística, Expedição Entrada, Expedição Saída, Manuseio, Estoque Triagem, Gravação + Serigrafia/Laser/Tampografia, Financeiro Contas a Receber, Financeiro Contas a Pagar, Departamento Pessoal, RH, Tecnologia).
- **Todos com `IS_EXTRANET = "Y"`** (site "ex"), embora não haja nenhum usuário externo. 18 de 20 são invisíveis e fechados; 2 estão **visíveis e abertos** a qualquer funcionário (Compras | Logística; Expedição | Entrada).
- 15 dos 20 têm **1 membro só** (o dono, o Diretor): na prática o time não está dentro do grupo do time.

### 2.5 Auditoria e integrações

Fonte: `main.eventlog.list` (REST 3.0, 5 registros mais recentes, só os tipos foram lidos).
- O **Registro de eventos está ligado** e responde pela API (logins `USER_AUTHORIZE` por navegador, app do celular e REST).
- **Todas as chamadas de integração registradas entram como o usuário 1 (o Diretor)**, inclusive as do MCP usado neste levantamento. Ou seja: robôs e integrações têm **o poder total do dono** e, no log, **não se distinguem dele** (L9). **Risco:** exposição do legado aceita até o corte (DEC-18).
- O endereço de cada chamada REST fica gravado no log **com o código secreto do webhook dentro**. Quem lê o Registro de eventos vê o segredo — o log tem de ser tratado como dado secreto (o código não foi copiado para cá).

### 2.6 Telas de permissões do portal (lidas em 06/12/2026)

Os papéis do CRM e das Automações Inteligentes não saem pela API (L3); foram lidos nas próprias telas, pelo navegador logado do dono, **só leitura** (nada salvo): `fontes/bx2/ACESSOS-TELAS.md` (matriz completa por entidade, funil e etapa no §1 dele). Isto substitui o encaixe que estava aqui. Pessoas: só nome e cargo; quem a tela mostra sem cargo aparece como "usuário".

| Tela | O que a tela mostra (06/12/2026) | Onde muda este anexo |
|---|---|---|
| CRM > Permissões de acesso | **Só 3 papéis no CRM.** **Administrador**: grupo Administradores + Joaquim (Diretor), Abner Pereira (Coord. Tecnologia e Processos), Danila Silva (Financeiro) e 2 usuários de integração ("LogPromo" e "Departamento – Tecnologia"). **Comercial – SDR**: grupo TIME COMERCIAL SDR + 2 usuários. **Comercial – Closer**: o departamento Comercial – Closer. O SDR **lê só os próprios** contatos, mas **adiciona e edita todos**, e lê e edita **todas** as empresas; o Closer faz tudo **só nos próprios**; exportar, importar e excluir: **só o Administrador** (`ACESSOS-TELAS.md` §0 itens 1–2, §1) | §4.10 (conferência abaixo da matriz) |
| Cada Automação Inteligente > Permissões | **20 seções sem papel nenhum** (Compras, Compras 2.0, Contas a Pagar, Contas a Receber, RH, DP, Controladoria, Estoque, Tecnologia, Limpeza, Manuseio, Produtividade, Agentes IA…): na prática só o **administrador do portal** entra — inclusive nas SPAs sensíveis (Férias, Remuneração, PIX e Transferências, Conciliação, Banco de Talentos), que ficam nessas seções. As 5 seções com papel usam **papéis de rascunho**: Logística ("COORDENADOR – LOGÍSTICA" + 2 "Nome da função"), Artes ("LIBERADO ARTES", "TESTE ARTES 16/10", "Nome da função"), Gravação (1 "Nome da função"), Expedição ("JOAQUIM – DIRETOR", "TESTE JUCA"), Inteligência (1 "Nome da função" com 6 membros). Formulários, Widgets, Fornecedores e "Soluções automatizadas" usam os papéis padrão do Bitrix (+ "ADM/Compras/Financeiro" e "Comercial – Teste" em Fornecedores) (§0 itens 3–5, §2) | §2.3 (responde o "quem tem nível abertos": ninguém além do administrador); §4.10 |
| Tarefas > Permissões | 3 papéis: **Acesso total** (Diretor e Coord. Tecnologia e Processos), **Supervisor** (ninguém adicionado à mão; o Bitrix aplica aos chefes de departamento) e **Colaborador** (padrão de todos; 1 usuário adicionado à mão). O **Colaborador** pode delegar, atribuir tarefa a qualquer departamento, **exportar e importar tarefas** e criar fluxos e regras de automação nas próprias tarefas; não vê as tarefas de outros departamentos. Ninguém gerencia as permissões pela tela (§3) | §4.10 (linha de tarefas e linha "Exportar") |
| Processos de usuário e listas | 8 processos: 5 de 2019 com aprovação chefe → Diretor (despesas, pedido de compra, solicitações gerais, viagem, ausência) e 3 de 2025 só com formulário (contratação, atualizar dados, serviço de serigrafia); 4 listas; 0 a 2 itens visíveis; "Meus processos" do dono vazio (§4) | §1.7; herdeiros no `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` §7.8 |
| CRM > Outras configurações e Telefonia | **Lead automático por ligação:** as 5 linhas criam lead para **todas as chamadas — de entrada e de saída** — de número desconhecido, com a origem "Marketing \| Whatsapp"; é configuração da linha, não robô. **Controle de duplicados ligado** para Lead, Contato e Empresa. Lead, contato, empresa, negócio e orçamento nascem **"disponíveis para todos"**; a conversão cria contato, empresa e negócio sozinha; e-mail para endereço fora do CRM cria um **Contato**; excluir manda para a lixeira; exportação, exibição e exclusão ficam registradas (§5.1, §5.2, §5.4) | §4.10; no herdeiro só ligação **de entrada** vira lead (RB-027, RB-029) e a duplicidade é trava pelo CNPJ no Singu (RB-051) |
| Configurações > Ferramentas / menu | NÃO LIDO nesta passada | §4.6 |
| Lista de administradores | A tela mostra o grupo "Administradores" dentro do papel Administrador, mas não lista quem está no grupo: NÃO CONFERÍVEL (§6) | §4.7 |
| Drive e permissões internas dos grupos | NÃO LIDO (permissão por pasta só no pop-up de cada pasta; membros dos grupos já vieram pela API) (§6) | §1.6, §2.4 |

**O que isso quer dizer para o desenho (proposta):** (1) na Promo, o Bitrix usa a matriz de papéis em **um lugar só** — o CRM comercial; o resto do processo roda com o administrador do portal. Não há "papéis de área" para copiar: as colunas de área da §4.10 nascem do zero, para o dono corrigir. (2) Papéis de rascunho e de teste ("Nome da função", "TESTE ARTES 16/10", "TESTE JUCA") não são herdados. (3) "Toda ligação vira lead", "tudo nasce disponível para todos" e "colaborador exporta tarefas" são justamente os pontos que o herdeiro muda (RN-06, DD-45, regra 8 "nenhuma informação sai do sistema"). **Risco:** enquanto o Bitrix estiver em uso: as SPAs sensíveis só têm o administrador do portal, e o grupo Administradores não é conferível pela tela.

---

## 3. Como cada sistema do ecossistema controla acesso hoje

Fonte: `git grep/show origin/main` de 06/12/2026 nos 14 repositórios (Zapp = `Zapp_Web_V3`). Citação: `Repo:caminho:linha`; migrations em `supabase/migrations/`, abreviadas por timestamp (`20260728140000_*.sql`). Contagens de policies = linhas em todo o histórico de migrations (inclui policies já derrubadas): ordem de grandeza, **não** retrato do banco. **Nenhum banco foi consultado: o estado real de cada risco é NÃO VERIFICADO até a consulta somente-leitura.** Conferidos à mão por este agente: Finance `has_any_role`, Zapp `create-user`, Lalamove `has_role`.

### 3.1 Resumo por sistema

| Sistema | Papéis (como estão guardados) | Função que o banco usa para checar | Checa se a pessoa está **ativa**? | Recorte de dados nas regras do banco | Guarda na tela | Tabela de permissões fina | Auditoria | Papel dado no cadastro |
|---|---|---|---|---|---|---|---|---|
| **Finance** | enum `app_role` (admin, financeiro, operacional, visualizador + contador, manager, operator, viewer) + papel por empresa `org_papel` | `has_role`, `has_any_role`, `has_permission`, `empresa_acessivel` | `has_role` e `has_permission` **sim**; **`has_any_role` não** (K5) | por **empresa** (multiempresa) | `PermissionGate`, `ProtectedRoute` (+ MFA) | `permissions(name, module)` + `role_permissions` | `audit_logs`, `user_action_audit`, auditoria cross-tenant | **1º usuário = admin**; demais visualizador; tem **SCIM** e SSO |
| **Champions** | admin, manager, salesperson (+ sdr/closer/hybrid) | `has_role`, `get_user_role`, `is_admin_or_manager`, `has_permission(resource, action)` | não (`is_active` só em `salespeople`) | dono / papel; `teams` existe sem uso | `ProtectedRoute`, tela `PermissionMatrix` | `permissions(resource, action)`; **JSON fonte única + gerador + teste** | **gatilho genérico com mascaramento de dado pessoal** | salesperson |
| **Gifts** | admin, manager, vendedor, supervisor, dev, agente, coordenador + `org_role` | `has_role` (virou INVOKER), `is_admin()` (= supervisor ou acima) | não | dono / organização | `ProtectedRoute`, `AdminRoute`, `DevRoute` | `permissions(code)` + `role_permissions` | gatilho genérico com redação de dado pessoal e segredo | vendedor; edge `manage-users` derruba sessões ao desativar |
| **Supply** | admin, coordinator, buyer, finance, viewer, supplier | `has_role`, `has_permission(module, action)` | não | tenant / organização | `PermissionGate`, `ProtectedRoute` | `permissions(module, action)` + `role_permissions` | **trilha só de inclusão com elo de hash** | viewer; tem **SCIM** (`active=false` bloqueia) |
| **Design** | owner, admin, designer, approver, viewer (por organização) | `has_role`, `has_any_role`, `is_member_of` (por organização) | não | organização (0 policies `USING(true)`) | **só exige login** | não tem | particionada + gatilho | quem cria a organização vira owner; convite por código |
| **Fast** | coordinator, operator, manager, admin | `has_role` (2 versões), `has_permission` | **sim** | papel / tudo | `ProtectedRoute` (`allowedRoles`, `requiredPermission`) e menu | `role_permissions(... is_granted)` | elo de hash + `login_audit` | operator |
| **Estoki** | operador, supervisor, admin (por tenant) | `has_role` com tenant | não | tenant / papel | `RoleRoute`, `AccessControl` | `permissions(code)` + `role_permissions(granted_by)` | linhas sensíveis, `login_logs` | operador |
| **Loggi** | admin, user | `has_role`, `has_permission` | não | **autenticado vê tudo** | `ProtectedRoute`, `PermissionGate` | `permissions(code, module)` (leitura aberta) | particionada + gatilho | user |
| **Lalamove** | admin, manager, operator, viewer; `user_roles` com `is_active`, **`expires_at`**, `assigned_by` | `has_role`, `has_permission` | **sim + prazo + só o próprio** | papel / tudo | `PermissionGate` | `permissions(module, action)` | `audit_log`, `auth_logs` | nenhum (papel entra à mão); **espelho do DP** (colaboradores, cargos, departamentos) só leitura |
| **Singu** | admin, manager, salesperson, moderator, user | `has_role` | não | **dono = carteira do vendedor** | `RequireAdmin`, `useRBAC` | `permissions` + `role_permissions` | particionada + por entidade | **nenhum** |
| **Zapp V3** | admin, manager, supervisor, agent, special_agent, dev (enum **só no snapshot**, não em migration) | `zapp.has_role`, `user_has_permission` | não | responsável pelo contato **ou** admin/supervisor; **departamento e fila não aplicados** | menu por papel (`requiredRoles`) | `zapp.permissions` + `role_permissions` | `audit_logs` + `log_security_event` | agent |
| **DP V3** | `app_role` (admin, gestor, rh, user, supervisor, coordenador) + `dp_user_role` (colaborador, gestor, rh, auditoria, admin, dpo) | `has_role`, `is_admin`, `dp_has_role`, `pode_gerir_rh_para` | só `dp_has_role` (com prazo) | **empresa** | `AdminRoute`, `PermissionRoute` (+ MFA) | **`controle_acesso`: perfil × recurso × ler/escrever/deletar/exportar, por empresa**, com tela | `log_audit_change` + mascaramento | user; edge `admin-usuarios` só dentro do DP |
| **Fator X** | **papéis como dados** (`roles` com key, level, is_system, is_active) + `user_roles` por workspace | `user_has_permission(user, workspace, key)` | não (ignora `roles.is_active`) | dono / workspace | `ProtectedRoute(permission)`, `useRBAC` | `permissions('modulo.acao')` + `role_permissions` | particionada + gatilho | **todo cadastro vira admin do próprio workspace** |
| **Task Gifts** | admin, manager, employee + `departments` e `team_members(is_manager)` | `has_role`, `is_department_manager` | não | dono / **departamento (gestor vê o time)** | `ProtectedRoute` (papel, permissão, nível mínimo), `RolePermissionsManager` | `permissions` + `roles` + `role_permissions` | `audit_logs`, logs de IP e geolocalização | nenhum |

**Leitura para o dono:**
- **Todos os 14 têm papéis e quase todos têm uma tabela de permissões fina** — mas **cada um inventou a sua**, com nomes de papel diferentes (vendedor / salesperson / sales / agent / user…). Não existe papel comum entre sistemas.
- **Só 3 de 14 conferem, na função do banco, se a pessoa ainda está ativa** (Fast, Lalamove e parte do Finance/DP). Nos outros 11, quem é desligado continua passando nas regras do banco até alguém tirar o papel à mão.
- **Só 2 de 14 recortam por departamento no banco** (Task Gifts de fato; Zapp tem as funções, mas não as usa nas regras). O "nível departamento" do Bitrix praticamente não existe hoje no ecossistema. O recorte "próprio" (carteira) existe forte no Singu.
- **Nenhum sistema tem permissão por etapa do kanban** ("mover para a etapa X") nem "ver valores" separado de "ver o cartão".
- **Todos têm login Google no código**; o plano-D36 depende de as pessoas terem conta Google da empresa (§2.2).

### 3.2 Pontos já conhecidos, conferidos

| Ponto | Situação no código | Evidência |
|---|---|---|
| **K5 — Finance `has_any_role` não checa `is_active`** | **CONFIRMADO.** `has_role` e `has_permission` checam; `has_any_role` só olha `user_roles` e aparece em ~307 linhas de policies | `Promo_Finance_V2:supabase/migrations/20260728140000_fix_has_any_role.sql:3-14`; `has_role` com ativo em `20260825110000_reconciliar_schema_v3_completo.sql:2698-2710` |
| **K5-04 — DP V3 não provisiona nem revoga acesso nos outros sistemas** | **CONFIRMADO.** A edge `admin-usuarios` convida, desativa e reativa **só no DP**; a edge `webhook` recebe admissão e desligamento e **não processa**; o único consumidor de pessoas do DP é o espelho somente leitura do Lalamove | `Departamento_Pessoal_V3:supabase/functions/admin-usuarios/index.ts:45-63,154,212`; `supabase/functions/webhook/index.ts:243-259`; `Lalamove_V2:supabase/migrations/20261215090000_espelho_colaboradores_dp.sql:1-60` |
| **D36 — login único Google** | Botão/fluxo Google existe nos 14 fronts; SSO corporativo e SCIM prontos só no Finance (`scim-server`, `sso-*`) e SCIM no Supply (`scim-v2`) | ex.: `Promo_Finance_V2:supabase/functions/scim-server/index.ts`; `Promo_Supply_V2:supabase/functions/scim-v2/index.ts:189-208` |
| **RN-30 — Zapp por departamento** | **[PARCIAL]**: existem `zapp.departments`, `profiles.department_id`, filas e membros de fila, e as funções `get_user_department`, `can_supervise_profile`, `can_user_see_contact` (supervisor vê só o próprio departamento); **nenhuma regra de contatos/conversas usa essas funções**; a visibilidade real é "responsável pelo contato ou admin/supervisor" | `Zapp_Web_V3:supabase/migrations/20260902040000_materialize_rbac_functions_and_policies.sql:60-133`; `scripts/decouple/snapshots/zapp_schema_snapshot.sql:20058` (`is_contact_visible_to_user`), `:37508` (departamento nasce inativo) |
| **RN-36 — trilha de auditoria** | **Existe e é reaproveitável** em vários: gatilho genérico com mascaramento (Champions, Gifts), trilha só de inclusão com elo de hash (Supply, Fast), particionada por mês (Design, Loggi, Singu, Fator X) | `Promo_Champions_V2.1:supabase/migrations/20261001193100_audit_log_canonical.sql:148,196,290`; `Promo_Supply_V2:supabase/migrations/20261117210000_*.sql:85,170,238` |

### 3.3 Melhor código para reaproveitar no `promo-acessos` (nada construído duas vezes)

| Peça do componente (§4.9) | Reaproveitar de | Por quê | Ajuste necessário |
|---|---|---|---|
| **Papéis como dados, permissão `modulo.acao`, escopo** | `Fator_X_V2:supabase/migrations/20260405000002_rbac_system.sql:8-63` | único modelo que não precisa mudar o tipo `enum` em cada banco para criar papel novo; o `workspace_id` vira "sistema/empresa" | conferir `is_active`; fixar `search_path` em `user_has_permission` (`:213-228`) |
| **Checagem com ativo + prazo + "só o próprio"** | `Lalamove_V2:supabase/migrations/20260712210653_*.sql:1-36` e `20251231115949_*.sql:9-21` (`user_roles` com `is_active`, `expires_at`, `assigned_by`) | é exatamente a regra do desligamento valer na hora e do acesso com prazo (§4.3) | acrescentar nível (P/D/DS/A/T), etapa e NEG |
| **Uma fonte que gera banco e tela, com teste de divergência** | `Promo_Champions_V2.1:src/config/role-permissions.json` + `scripts/generate-role-permissions-seed.mjs` + `src/hooks/rolePermissions.test.ts` | resolve o problema geral "a tela diz uma coisa, o banco outra" | a fonte passa a ser a matriz publicada pelo DP |
| **Matriz perfil × recurso × ler/escrever/deletar/exportar + tela** | `Departamento_Pessoal_V3:supabase/migrations/20260516174828_*.sql:122-156` + `src/pages/ControleAcessoPage.tsx` | é a semente da Central de Acessos; já tem "exportar" como coluna | ligar usuário → perfil (**NÃO VERIFICADO** onde isso está hoje); acrescentar sistema, funil, etapa, nível |
| **Recorte por departamento e chefe** | `Task_Gifts_V2:supabase/migrations/20251212193329_*.sql:40,56` (`is_department_manager`) e as funções do Zapp (`can_user_see_contact`) | base do nível D/DS e do "chefe vê o time" | departamento vindo do DP, não cadastro local |
| **Provisionar e desativar por padrão aberto (SCIM)** | `Promo_Finance_V2:supabase/functions/scim-server/index.ts`; `Promo_Supply_V2:supabase/functions/scim-v2/index.ts:189-208` | o DP pode chamar esse mesmo formato em todos | os outros 12 sistemas ganham o receptor `acesso-sync` (§4.9) |
| **Derrubar sessões ao desativar** | `Promo_Gifts_V4:supabase/functions/manage-users/index.ts:289` | o desligamento corta quem já está logado | — |
| **Auditoria (RN-36)** | gatilho genérico `Promo_Champions_V2.1:.../20261001193100_audit_log_canonical.sql:148-300` + trilha com elo de hash `Promo_Supply_V2:.../20261117210000_*.sql` | um gatilho liga em qualquer tabela; o elo de hash impede adulteração | consolidar no DP |
| **Menu por papel** | `Fast_Gravacoes_V2:src/components/layout/sidebar/sidebarNavConfig.ts`, `Zapp_Web_V3:src/components/layout/sidebarNavConfig.ts:70-130` | já declaram o que cada item exige | trocar papel fixo por `pode(entidade, acao)` |

---

## 4. Desenho: "estilo Bitrix, melhorado" para os 14 sistemas (proposta)

### 4.1 Princípios

1. **Uma fonte de verdade de pessoas (DP V3):** quem existe, se está ativo, cargo, departamento (árvore), **chefe** e **vice** de cada departamento, e quais papéis tem. Cada sistema guarda só uma **cópia** para decidir rápido (02-FONTES-DA-VERDADE, linha "Identidade e acesso").
2. **Uma matriz de permissões para todos os sistemas**, no formato do Bitrix (§1.1), editada numa tela só.
3. **Começa fechado:** papel novo nasce sem permissão (como as SPAs do Bitrix); pessoa sem papel não vê nada além do próprio perfil.
4. **A proteção mora no banco:** esconder botão é conforto; a linha que a pessoa não pode ver **não sai do banco** (RLS) e a ação que ela não pode fazer **é recusada pela função** que executa (travas do anexo de automação).
5. **Tudo tem dono e nome:** nada de conta compartilhada; robô tem identidade própria; cada mudança e cada recusa ficam registradas (RN-36).
6. **Nenhuma informação sai do sistema:** "Exportar" e "Baixar em lote" ficam **desligados para todos** por padrão; só o que já existe hoje como caminho de download continua, e só para quem já tem (regra 8 do dono).

### 4.2 O que fica em cada lugar

```
            DP V3 (fonte)                                   Cada sistema (cópia + aplicação)
 ┌──────────────────────────────────┐   acesso.provisionar   ┌───────────────────────────────────────┐
 │ colaborador (ativo, e-mail Google)│ ─────────────────────► │ acesso_usuario (cópia: ativo, deptos, │
 │ departamento (árvore, chefe, vice)│   acesso.alterado      │   chefias, papéis, validade)          │
 │ cargo → papéis padrão             │ ─────────────────────► │ acesso_permissao (matriz compilada    │
 │ papel → permissões (a MATRIZ)     │   acesso.revogar       │   só deste sistema)                   │
 │ atribuição (quem, papel, prazo)   │ ─────────────────────► │ função acesso_pode(...)  → RLS        │
 │ restrição de campo / negar        │   acesso.matriz.       │ gancho useAcesso()      → menu/botões │
 │ Central de Acessos (tela)         │   publicada (versão)   │ robôs/travas consultam acesso_pode    │
 │ trilha de auditoria de acesso     │ ◄───────────────────── │ acesso_auditoria (append-only)        │
 └──────────────────────────────────┘   acesso.aplicado /    └───────────────────────────────────────┘
                                         acesso.negado
```

### 4.3 Os níveis (iguais ao Bitrix, mais dois)

| Nível | Significa | Quando usar |
|---|---|---|
| **0 — Nenhum** | não vê / não faz | padrão |
| **P — Próprio** | cartões em que a pessoa é **responsável**, **criadora** ou **observadora** (observador só lê, salvo "editar quando observador") | vendedor, designer, técnico |
| **D — Departamento** | cartões cujo responsável está **hoje** no mesmo departamento | analista que cobre colega |
| **DS — Departamento e subdepartamentos** | idem, descendo a árvore | coordenação (Gravação vê Laser, Serigrafia…) |
| **A — Abertos** | cartões marcados "aberto" + os do nível anterior | fila comum (lead sem dono, pedido aguardando compra) |
| **T — Todos** | todos | diretoria, áreas que atendem a empresa inteira |
| **NEG — Negar** (novo) | vence qualquer permissão de outro papel | dados sensíveis (salário, chave PIX, monitoramento) |
| **+prazo** (novo) | qualquer nível com início e fim | substituto de férias, auditoria pontual |

Regra de combinação: **o maior nível entre os papéis vale, exceto onde houver NEG** (corrige L1). "Departamento" é calculado na hora pelo departamento atual do responsável (corrige L4).

### 4.4 As ações (por tipo de cartão, funil e etapa)

| Ação | Igual ao Bitrix? | Observação |
|---|---|---|
| Ler | sim | sem "ler", nada mais vale |
| Criar | sim | |
| Editar | sim | por etapa, com "herdar" |
| Editar quando observador | sim | |
| **Cancelar** (no lugar de Excluir) | melhorado | nada é apagado: cancela com motivo (RN-11, RB-019); "excluir de verdade" fica só para o processo de limpeza, com dupla aprovação |
| **Mover para a etapa X** | sim | lista de etapas permitidas por papel; é o que liga com os robôs |
| **Ver valores** | sim ("valor no kanban") e ampliado | esconde soma da coluna **e** campos de dinheiro (custo, margem) |
| **Aprovar com alçada** | novo | ex.: pagar até R$ 5.000 (Clarkson), acima (Danila) — DD-43 |
| Robôs (editar regras do quadro) | sim | só coordenação do time; regra que mexe com dinheiro liga com 2ª aprovação (`anexos/AUTOMACAO-POR-ETAPA.md` ponto 3) |
| Configurar (funis, etapas, campos) | sim | é o "admin parcial" (§4.7) |
| Histórico | sim | |
| Exportar / Importar | sim, mas **desligado para todos** | regra 8; importação só pelo processo de carga com revisão |
| **Ver campo sensível X** | ampliado | vale para qualquer campo, não só personalizado (corrige L5) |

### 4.5 Como cada sistema aplica (as três camadas)

**(a) Banco — RLS** (proposta de forma; o código nasce no componente da §4.9):
- Cada tabela de cartão tem as colunas que o Bitrix também tem: `responsavel_id`, `criado_por`, `observadores[]`, `aberto` (sim/não), `funil`, `etapa`.
- Uma função única por sistema, `acesso_pode(entidade, acao, responsavel, criado_por, observadores, aberto, funil, etapa)`, `SECURITY DEFINER` com `SET search_path`, que: (1) **primeiro confere se a pessoa está ativa** e dentro do prazo (o defeito K5 do Finance é exatamente faltar isso); (2) lê a permissão já **compilada** daquela pessoa (uma linha por entidade × funil × etapa × ação, com o nível máximo já calculado e os NEG aplicados — corrige L10); (3) compara com o cartão.
- As políticas ficam curtas e iguais em todo sistema: `USING (acesso_pode('pedido','ler', responsavel_id, criado_por, observadores, aberto, funil, etapa))`; o `WITH CHECK` de update confere `editar` e, se a etapa mudou, `mover:<etapa nova>`.
- **Campo sensível:** sai da tabela principal para uma tabela ao lado com RLS própria (ex.: `fornecedor_dados_bancarios`, `colaborador_remuneracao`, `item_custo`). É o jeito simples e seguro de "esconder coluna" no Postgres.

**(b) Tela — menu, botões, colunas:**
- Um gancho `useAcesso()` carrega uma vez as permissões compiladas da pessoa e responde `pode('pedido','mover:Pagar', cartao)`.
- Cada item de menu declara o que exige (`requer: { entidade, acao }`); o menu se monta só com o que a pessoa pode (é o "usuário só vê o menu do que pode", §1.10). Botão sem permissão **não aparece**; coluna do kanban para onde ela não pode mover fica **sem área de soltar**; soma da coluna some sem "ver valores".
- Tela **"Ver como"** (o "Todos os funcionários" do Bitrix): o coordenador escolhe uma pessoa do time e vê o sistema como ela vê (só leitura, registrado na auditoria).

**(c) Robôs e travas** (liga com `anexos/AUTOMACAO-POR-ETAPA.md`):
- Gatilho "entrou na coluna" só dispara se quem moveu tinha `mover:<coluna>`; ações com dinheiro conferem a **alçada de quem moveu** (ponto 5 do anexo: quem não tem alçada só chega até "Aguardando aprovação").
- O robô executa com **identidade própria** (`robo:<sistema>:<regra>`) e um papel de robô só com as ações que a regra usa — nunca com o poder do dono (corrige L9 e o achado §2.5).
- Editar robôs = ação "Robôs" no quadro (coordenação do time); a trava na função de negócio continua valendo mesmo para admin.

### 4.6 Provisionar, alterar e revogar sem ninguém lembrar

| Momento | Quem dispara | O que acontece em cada sistema | Prazo |
|---|---|---|---|
| **Admissão** (DP V3, fase "acessos") | DP grava cargo e departamento | DP calcula os papéis padrão do cargo e emite `acesso.provisionar` com: id do colaborador, e-mail Google da empresa, departamentos, chefe, papéis **por sistema**, início/fim. Cada sistema cria o usuário (login só Google, plano-D36), grava a cópia e responde `acesso.aplicado` | mesmo dia; DP mostra o checklist "Gmail, Champions, Zapp…" ficando verde sozinho (herda a SPA 1262) |
| **Troca de cargo ou departamento** | DP | `acesso.alterado`; o sistema recompila; carteira e tarefas seguem as regras de transferência | minutos |
| **Férias/licença com substituto** | DP | atribuição **com prazo** ao substituto (mesmos papéis do titular, nível P sobre a carteira do titular); vence sozinha na volta | automático |
| **Desligamento** | DP | `acesso.revogar`: (1) TI suspende a conta Google (corta o login único em todos); (2) cada sistema marca inativo, **derruba as sessões abertas** e devolve a carteira à fila (RN-19); (3) responde `acesso.aplicado` | **minutos**; RB-161 pede < 5 min |
| **Conta parada > 90 dias** (novo) | rotina diária | suspende e avisa o chefe; reativa com um clique do chefe | automático |
| **Conferência diária** | rotina | cada sistema manda a lista de usuários ativos; o DP compara com quem está ativo e aponta sobra (conta sem colaborador) e falta | diário; herda a SPA 1270 "Auditoria \| Acessos" |
| **Revisão mensal** (novo) | DP envia ao chefe | "estas pessoas do seu time têm estes acessos — confirma?"; sem resposta em 7 dias, os acessos fora do padrão do cargo caem | mensal (RB-160 "quem tem acesso a quê") |

### 4.7 Admin parcial por área

| Quem | Pode configurar | Não pode |
|---|---|---|
| **Dono/Diretor** | tudo; dá e tira admin | — (toda ação dele também fica registrada) |
| **Coordenação de cada time** (Compras, Logística, Gravação, Manuseio, Expedição, Artes, Triagem, Comercial quando houver titular — DD-33) | etapas, campos, robôs e "ver como" **dos quadros do próprio time**; pedir papel para alguém do time (vai à Central de Acessos para aprovação) | dar acesso a outro time; ligar robô de dinheiro sem 2ª aprovação; mexer na matriz de outro sistema |
| **Coordenadora financeira** (Danila Silva; DD-121) | admin do Finance (alçadas, contas, quadros); aprova papéis com dinheiro em todos os sistemas | — |
| **DP/RH** | Central de Acessos: atribuições, prazos, revisão mensal | criar papel novo ou mudar permissões de papel (vai ao dono) |
| **TI** | **admin técnico**: integrações, robôs, contas de robô, suporte, "ver como" com registro | **não vê dado de negócio** por ser TI (salário, PIX, valores, conversas): só o que o papel de negócio dele der (corrige L5) |
| **Emergência ("quebrar o vidro")** | o dono libera acesso total temporário (ex.: 2 h) a alguém de TI para resolver um problema | vence sozinho; o registro avisa o dono no Zapp |

Mudanças que exigem **duas pessoas** (proposta): dar papel de admin; dar ação de pagamento ou "aprovar com alçada"; tirar um NEG; ligar exportação para alguém.

### 4.8 Auditoria (RN-36)

Tabela `acesso_auditoria` em cada sistema e consolidada no DP V3, **só inserção** (ninguém altera nem apaga), selada por lote a cada hora e guardada 5 anos (`B-MATRIZ-DE-INTEGRACOES.md` linha 58). Registra:
- login (de onde, quando, por qual meio) e logout forçado;
- **dar, mudar e tirar acesso** (quem pediu, quem aprovou, motivo, prazo);
- **recusa** (alguém tentou abrir ou mover e foi barrado) — é o sinal mais útil para achar tanto erro de configuração quanto curiosidade indevida;
- abertura de **campo sensível** e uso do "ver como";
- toda ação de robô e integração com a identidade do robô.

Relatórios prontos: "quem tem acesso a quê" (por pessoa, por sistema, por dado sensível); "quem viu o salário/PIX de X no último mês"; "recusas por pessoa"; "contas sem colaborador".

### 4.9 O componente compartilhado `promo-acessos` (nada construído duas vezes)

Mesmo modelo do `promo-tarefas` (DD-88): **uma fonte, cópia versionada em cada sistema**, atualizada por PR.

| Peça | Onde roda | Conteúdo |
|---|---|---|
| **Modelo de migration** | cada sistema | tabelas `acesso_usuario` (liga o login ao colaborador do DP V3; no `promo-tarefas` já existe `tarefas_meu_colaborador_id()`, que devolve nulo para conta inativa ou vencida = sem acesso — decisão técnica de 06/12, `promo-tarefas` `README.md:51`, `sql/promo_tarefas_modelo.sql:46`), `acesso_permissao` (compilada), `acesso_auditoria`; função `acesso_pode(...)` (`SECURITY DEFINER`, `SET search_path`, confere ativo e prazo primeiro); gatilho genérico de auditoria; GRANT + RLS + policy na mesma migration (regra do dono para tabela nova) |
| **Receptor de eventos** | edge function `acesso-sync` em cada sistema | aplica `acesso.provisionar/alterado/revogar/matriz.publicada`, derruba sessões, responde `acesso.aplicado` |
| **Pacote de tela** | cada front | `<AcessoProvider>`, `useAcesso()`, `<Pode acao=…>`, filtro de menu, kanban que respeita "mover para etapa" e "ver valores", tela "Ver como" |
| **Central de Acessos** | só no DP V3 | matriz no formato do Bitrix (linhas = ações por entidade/etapa; colunas = papéis; célula = nível), clonar papel, herdar por etapa, atribuições com prazo, revisão mensal, relatórios, fila de aprovação dupla |
| **Base reaproveitada** | — | ver §3.3 (melhor código existente) |

### 4.10 Matriz inicial por departamento (proposta, para o dono corrigir)

Base: departamentos e cargos reais do Bitrix (§2.1), papéis do sistema dono de cada processo (`00-CAPA-E-VISAO-GERAL.md` §1.3) e regras já decididas (RN-19, RN-27, RN-30, DD-43). **Leitura da célula:** `ler/editar`, com os níveis da §4.3 (0, P, D, DS, A, T). Sufixos: **M** = move só nas etapas do próprio time; **$** = vê valores; **✔** = aprova com alçada; **NEG** = negado mesmo que outro papel dê. Coordenação de cada time = mesma linha do time com nível **DS** onde o time tem **P** ou **D**.

| Sistema · dado | Comercial Closer | SDR | Compras | Artes (Criação e Final) | Triagem / Estoque / Expedição | Gravação | Manuseio | Logística | Fin. Contas a Pagar | Fin. Receber e Faturamento | RH / DP | TI | Diretoria |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Champions** · orçamento e pedido | P/P $ M | P/P (até "qualificado") | T/0 a partir de "aprovado" (sem margem) | T/0 a partir de "arte" | T/0 a partir de "produção" | T/0 a partir de "produção" | T/0 a partir de "produção" | T/0 + campos de entrega editáveis | 0 | T/E só campos de crédito, NF e boleto $ | 0 | T/0 sem $ | T/T $ ✔ |
| **Champions** · comissão e metas | P/0 $ | P/0 $ | 0 | 0 | 0 | 0 | 0 | 0 | T/0 $ (paga) | 0 | 0 | 0 | T/T $ ✔ |
| **Singu** · clientes (empresa e contato) | P (carteira)/P; A/0 para leads sem dono | P/P (prospects) | 0 | P/0 via pedido (nome e marca) | 0 | 0 | 0 | P/0 via pedido (endereço) | 0 | T/E dados fiscais e crédito | 0 | T/0 | T/T |
| **Singu** · fornecedores | 0 | 0 | T/E | 0 | T/0 | T/0 (gravadoras) | 0 | T/0 | T/E **dados bancários: NEG para os demais** (troca de chave = fluxo de 24 h) | 0 | 0 | T/0 sem banco | T/T |
| **Singu** · transportadoras | 0 | 0 | T/0 | 0 | T/0 | 0 | 0 | T/E | T/0 | 0 | 0 | T/0 | T/T |
| **Promo Lux** · prospecção | **0** (RN-27) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | T/0 | T/T (+ Inteligência de Dados DS/DS) |
| **Zapp** · conversas (RN-30) | P (seu número)/P | P/P | D/D (linhas de Compras) | D/D | D/D | D/D | D/D | D/D | D/D | D/D | D/D | **0 conteúdo** (só configuração) | T/0 |
| **Gifts** · produtos e personalização | T/0 (preço de venda; custo NEG) | T/0 idem | T/E $ (custo) | T/0 | T/0 | T/0 técnicas | 0 | T/0 (peso/medidas) | T/0 $ | T/0 $ | 0 | T/0 | T/T $ |
| **Supply** · cotação e ordem de compra | P/0 status do seu pedido | 0 | D/D $ M | T/0 (ficha da O.S.) | T/0 previsão de chegada | T/0 | 0 | T/E liberação de coleta | T/0 $ | 0 | 0 | 0 | T/T $ ✔ |
| **Design** · arte, mockup e fechamento de O.S. | P/E (aprovação do cliente) | 0 | T/0 | P/P M (designer); DS/DS (coordenação) | T/0 | T/0 | T/0 | 0 | 0 | 0 | 0 | 0 | T/T |
| **Fast** · fila de gravação e manuseio | P/0 status | 0 | T/0 | T/0 | T/0 | P/P M (técnico); DS/DS (coordenação) | D/D M | T/0 | 0 | 0 | 0 | 0 | T/T |
| **Estoki** · recebimento, triagem, estoque, romaneio | P/0 status | 0 | T/0 (reprovações) | 0 | D/D M | T/0 | T/0 | T/E romaneio | 0 | 0 | 0 | 0 | T/T |
| **Loggi** · frete, coleta, despacho, rastreio | P/0 rastreio | 0 | T/E (pedir coleta) | 0 | T/E despacho | 0 | 0 | D/D $ M | T/0 $ (frete a pagar) | 0 | 0 | 0 | T/T $ |
| **Lalamove** · corridas | 0 | 0 | 0 | 0 | T/0 | 0 | 0 | D/D $ | T/0 $ | 0 | 0 | 0 | T/T |
| **Finance** · contas a pagar | 0 | 0 | P/0 **só status** do pagamento que pediu (5.13) | 0 | 0 | 0 | 0 | P/0 status | D/D $ M ✔ até R$ 5.000 (analista financeiro); ✔ acima só a coordenadora financeira (DD-43) | 0 | P/0 status (folha) | 0 | T/T $ ✔ |
| **Finance** · crédito, receber, NF, boleto, cobrança | P/0 status do seu cliente | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | D/D $ M ✔ crédito | 0 | 0 | T/T $ ✔ |
| **Finance** · conciliação, controladoria, patrimônio | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | T/0 $ (conciliação) | T/0 $ | 0 | T/E patrimônio de TI (computador, celular) | T/T $ |
| **DP V3** · cadastro, ponto, férias | P/0 (o próprio) | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | T/T | cargo, departamento e situação via evento; **dados pessoais NEG** | T/T |
| **DP V3** · salário, folha, remuneração variável | P/0 (o próprio holerite) | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | P/0 | T/0 $ (paga a folha) | 0 | T/T $ | **NEG** | T/T $ |
| **DP V3** · chefe sobre o time | — | — | — | — | — | — | — | — | — | — | — | — | — |
| ↳ (linha especial) | o **chefe** de cada departamento vê ponto, férias e ocorrências **dos subordinados** (código `IU` do Bitrix), **sem salário** | | | | | | | | | | | | |
| **Fator X** · agentes de IA | P/0 (o agente dele, RN-29) | P/0 | P/0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | T/T | T/T |
| **Task Gifts** · pontos (só dá pontos pelas tarefas concluídas; as tarefas ficam no mini módulo de cada sistema e em "Minhas tarefas" do Zapp, DD-88 f) | P/P | P/P | P/P | P/P | P/P | P/P | P/P | P/P | P/P | P/P | P/P | P/P | T/0 |
| **Visão / Sentinela** · monitoramento | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | T/0 técnico (só depois do termo assinado, RN-36) | T/T |
| **Exportar / baixar em lote** (todos os sistemas) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (regra 8; exceção só por decisão do dono) |


**Conferência da matriz contra as telas do Bitrix (06/12/2026, `fontes/bx2/ACESSOS-TELAS.md`; §2.6):**

| Ponto da matriz | O que o Bitrix tem hoje | Leitura |
|---|---|---|
| Closer "P/P" (Champions, Singu) | Comercial – Closer: tudo só nos **próprios** | Igual — a matriz confirma o que já funciona |
| SDR "P/P (prospects)" | Comercial – SDR lê só os próprios contatos, mas **adiciona e edita todos** e lê e edita **todas** as empresas | Divergência: a proposta fecha o SDR nos próprios. Se o SDR deve editar empresa de outro é pergunta ao dono (somar às decisões da §6) |
| Colunas de área (Compras, Gravação, Estoque, Financeiro, RH/DP…) | Essas seções **não têm papel**; quem trabalha nelas é administrador do portal ou não tem acesso; as 5 seções com papel têm nomes de rascunho | Nada a herdar: tudo é desenho novo |
| Diretoria "T/T" e admin | O papel Administrador do CRM também inclui a Coord. Tecnologia e Processos, o Financeiro e 2 usuários de integração | No herdeiro: admin técnico **sem** dado de negócio (§4.7) e integração com usuário próprio, nunca o do Diretor (§2.5) |
| Linha "Exportar / baixar em lote" = 0 | No CRM só o Administrador exporta, mas em Tarefas **todo colaborador exporta e importa** | Divergência com a regra 8: no herdeiro, exportar tarefas também é 0 |
| Linha de tarefas (P/P; Diretoria T/0) | Tarefas: Colaborador vê as próprias e não as de outros departamentos; Acesso total = Diretor e Coord. Tecnologia e Processos; Supervisor (chefes) não tem "ver todas do departamento" | A linha P/P bate com o Colaborador; proposta: o chefe vê as tarefas do próprio departamento (DS), como a linha especial do DP V3 |
| Nível padrão dos cartões | Lead, contato, empresa, negócio e orçamento nascem "disponíveis para todos" (e todas as SPAs com `isSetOpenPermissions = "Y"`, §2.3) | No herdeiro nada nasce "aberto": o nível vem do papel (§4.3) |
| Lead e duplicidade | Lead criado por **toda** ligação (entrada e saída) nas 5 linhas; controle de duplicados ligado para Lead, Contato e Empresa | Lead só de ligação **de entrada** de número que o Singu não conhece (RB-027, RB-029); duplicidade = trava pelo CNPJ (RB-051) |

**Etapas com dono (exemplos do "mover para etapa", ligados aos robôs):**

| Quadro | Etapa | Quem pode mover para lá |
|---|---|---|
| Champions · pedido | "Aprovado pelo cliente" | o Closer responsável (P) |
| Champions · pedido | voltar de "Em produção" para trás | só Coordenação comercial ou Diretoria, com motivo |
| Design · arte | "Arte aprovada" | Closer responsável (aprovação do cliente) |
| Supply · O.S. | "Ficha aprovada" | Coordenação de Compras (P20) |
| Estoki · triagem | "Aprovado na triagem" / "Reprovado" | Triagem (D); libera o saldo do fornecedor (RN-21) |
| Fast · gravação | "1ª peça aprovada" | Coordenação de Gravação (DD-39) |
| Finance · contas a pagar | "Pagar" | Contas a Pagar com alçada do valor; sem alçada para em "Aguardando aprovação" (DD-43) |
| Loggi · coleta | "Coletado" | Logística (D) |

### 4.11 Ordem de implantação (proposta)

| Onda | O que | Por que primeiro | Depende de |
|---|---|---|---|
| **0 — Higiene (sem código)** | Bitrix: desativar as 2 contas ativas em Ex-Colaboradores (se confirmado), a conta "Claude Robô (convite antigo, descartar)", as 10 paradas > 90 dias que não voltam; marcar como chefe as coordenadoras que já existem pelo cargo (Compras, Estoque/Triagem, TI); passar os 2 terceiros para extranet/convidado; criar um usuário técnico para integrações no lugar do Diretor | fecha portas abertas hoje, em horas | dono confirmar a lista (§6) |
| **1 — Defeitos de acesso nos sistemas** | corrigir os riscos da §3 (ex.: K5 do Finance — função de papel sem checar ativo) | barato e de alto impacto | — |
| **2 — DP V3 como fonte** | árvore de departamentos com chefe e vice; cargo → papéis padrão; Central de Acessos (versão 1: atribuições, prazos); eventos `acesso.*` | é a base de tudo (RB-160) | Onda 1 |
| **3 — Componente `promo-acessos` no piloto** | piloto no **Finance** (onde o dano de acesso errado é maior: pagamento e PIX) | prova as 3 camadas e as alçadas | Onda 2 |
| **4 — Espalhar** | Champions e Singu (carteira por vendedor), Zapp (RN-30), depois Supply, Estoki, Fast, Loggi, Design, Gifts, Lalamove, Fator X, Task Gifts | um sistema por PR | Onda 3 |
| **5 — Login único Google** | contas do Workspace para as ~30 pessoas que usam Gmail genérico; ligar o login Google em cada sistema | plano-D36; o desligamento passa a cortar tudo de uma vez | Onda 2 |
| **6 — Revisão mensal e relatórios** | revisão pelo chefe, contas paradas, "quem viu o quê" | mantém limpo | Ondas 3–4 |

---

## 5. Riscos consolidados

Ordem por impacto. Repositório = código em `origin/main` de 06/12/2026; **estado no banco NÃO VERIFICADO** (falta a consulta somente leitura em cada projeto).

| # | Onde | Risco | Evidência | Onda |
|---|---|---|---|---|
| R1 | 11 de 14 sistemas | **Desligado continua entrando**: a função de papel não confere se a pessoa está ativa, e o DP não avisa ninguém (K5-04) | §3.1 coluna "checa ativo"; §3.2 | 1–2 |
| R2 | Bitrix | **Todas as integrações entram como o usuário do Diretor** (poder total, sem distinção no log); o código secreto do webhook fica gravado no Registro de eventos | `main.eventlog.list`, §2.5 | 0 |
| R3 | Finance | `has_any_role` sem `is_active` (K5), usada em ~307 linhas de policies | `Promo_Finance_V2:supabase/migrations/20260728140000_fix_has_any_role.sql:3-14` | 1 |
| R4 | Zapp | **Supervisor pode criar usuário admin**: a edge aceita o papel vindo do pedido e só exige que quem chama seja admin ou supervisor, sem comparar níveis | `Zapp_Web_V3:supabase/functions/create-user/index.ts:21,32,52-55` | 1 |
| R5 | Zapp | RN-30 não aplicado no banco; `queue_members` com leitura aberta; o enum de papéis não está em migration | `zapp_schema_snapshot.sql:20058`; `20260804000000_*.sql:10544` | 1 / 4 |
| R6 | Fator X | **Todo cadastro vira admin do próprio workspace**; `user_has_permission` sem `search_path` na definição | `Fator_X_V2:supabase/migrations/20260331110311_*.sql:33-34`; `20260405000002_*.sql:213-251` | 1 |
| R7 | Singu | policies `mcp_*` com `USING(true)` **sem limitar o papel** (valem até para quem não fez login) em empresas, contatos e clientes | `Singu_V2:supabase/migrations/20260410164154_*.sql:16-32` (limpeza parcial em `20260411012438_*.sql:21`) | 1 |
| R8 | Gifts | `is_admin()` deixa supervisor e dev passarem como admin; `has_role` virou `SECURITY INVOKER` | `Promo_Gifts_V4:supabase/migrations/20260426010557_*.sql:77-89`; `20260513000004_*.sql:11` | 1 |
| R9 | Bitrix | 2 contas ativas em "Ex-Colaboradores"; 10 ativas paradas > 90 dias; 2 robôs nunca usados ativos; 3 contas genéricas; 2 terceiros como funcionário | §2.2 | 0 |
| R10 | Bitrix | Todas as SPAs nascem "disponíveis para todos", inclusive Férias, Remuneração, PIX, Conciliação e Banco de Talentos | `crm.type.list` (`isSetOpenPermissions = "Y"`), §2.3 | 0 (conferir papéis nas telas) |
| R11 | Bitrix | 9 departamentos com gente e sem chefe (Comercial, Compras, Estoque, TI, RH, DP, raiz…) | `department.get`, §2.1 | 0 |
| R12 | Loggi, Lalamove, Fast, Estoki | "Autenticado vê tudo" em boa parte das tabelas (muitas `USING(true)`/`WITH CHECK(true)`) | contagens §3.1 | 4 |
| R13 | DP V3 | `dp_has_role` `SECURITY DEFINER` sem `search_path` | `Departamento_Pessoal_V3:supabase/migrations/20260912140000_*.sql:224-234` | 1 |
| R14 | Finance | primeiro usuário cadastrado vira admin (risco só em reinstalação) | `Promo_Finance_V2:supabase/migrations/20251214170739_*.sql:542-560` | 1 |
| R15 | Login Google | ~30 das 58 contas usam Gmail genérico, sem conta no domínio da empresa | §2.2 | 5 |
| R16 | Design | tela só exige login; não há guarda por papel | `Promo_Design_V2:src/components/ProtectedRoute.tsx` | 4 |

Já corrigidos no repositório (conferir no banco): Lalamove `user_roles` com UPDATE aberto (`20260828000003_*.sql:19` → removido em `20261128140000_harden_user_roles_rls.sql:23`); Champions `clients` DELETE aberto (`20251214012659_*.sql:34` → removido em `20251214025653_*.sql:62`).

---

## 6. Decisões do dono (5)

1. **O Closer vê só a própria carteira ou também os clientes "abertos"?** Proposta: só a carteira (P) + leads sem dono da fila (A), nunca a carteira de colega. Hoje, no Bitrix, todas as SPAs nascem "abertas" (§2.3).
2. **TI vê dado de negócio?** Proposta: não. TI é admin técnico; salário, PIX, valores e conversas só com "quebrar o vidro", com prazo e aviso ao dono.
3. **Exportar:** proposta = desligado para todos, inclusive diretoria, salvo exceção que o dono der por escrito, com prazo (regra 8).
4. **Contas da §2.2:** confirmar quem das 2 contas em "Ex-Colaboradores" e das 10 paradas > 90 dias ainda trabalha; o resto é desativado na Onda 0.
5. **Quem é a coordenação comercial** (DD-33) — sem ela, o nível "departamento" do Comercial cai no Diretor, e a aprovação de desconto e prazo continua sem dono.

## 7. Fontes

- Bitrix24 Helpdesk — Permissões do CRM: https://helpdesk.bitrix24.com/open/1332384/
- Bitrix24 Helpdesk — Permissões herdadas por etapa e boas práticas: https://helpdesk.bitrix24.com/open/14758402
- Bitrix24 Helpdesk — Permissões das Automações Inteligentes: https://helpdesk.bitrix24.com/open/24127540/
- Bitrix24 Helpdesk — Permissões de Tarefas: https://helpdesk.bitrix24.com/open/11734228/
- Bitrix24 Helpdesk — Grupos de trabalho (papéis e permissões): https://helpdesk.bitrix24.com/open/1353474 ; projetos: https://helpdesk.bitrix24.com/open/25990819/
- Bitrix24 Helpdesk — Campo personalizado visível só para selecionados: https://helpdesk.bitrix24.com/open/17232604/
- Bitrix24 Helpdesk — Drive (permissões): https://helpdesk.bitrix24.com/open/1332433/
- Bitrix24 Helpdesk — Administradores: https://helpdesk.bitrix24.com/open/5858885 ; extranet: https://helpdesk.bitrix24.com/open/18070866 ; collabs: https://helpdesk.bitrix24.com/manual/collab/
- Bitrix24 Helpdesk — Menu e ferramentas: https://helpdesk.bitrix24.com/open/21811398 ; https://helpdesk.bitrix24.com/open/25746895/
- Bitrix24 Helpdesk — Registro de eventos e histórico de login: https://helpdesk.bitrix24.com/open/19091828 ; https://helpdesk.bitrix24.com/open/17325010/
- Bitrix24 REST — `user.access` (códigos de acesso): https://apidocs.bitrix24.com/api-reference/common/users/user-access.html ; estrutura: https://apidocs.bitrix24.com/api-reference/departments/index.html ; registro de eventos: https://apidocs.bitrix24.com/api-reference/event-log/index.html
- Bitrix (framework interno de permissões): https://training.bitrix24.com/api_d7/bitrix/main/access/concept.php
- Portal Promo (REST, 06/12/2026): `department.get`, `user.get`, `crm.type.list`, `crm.automatedsolution.list`, `sonet_group.get`, `crm.category.list`, `main.eventlog.list` (v3).
