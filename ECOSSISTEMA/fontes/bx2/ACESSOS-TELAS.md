# Permissões de acesso e configurações de automação do Bitrix24 — leitura de tela (06/12/2026)

Só leitura: o JSON que as próprias telas carregam (CRM → Configurações → Permissões de acesso, inclusive a ação de leitura `getData` que a tela usa ao trocar de seção no menu), as páginas de configuração (GET) e as páginas de processos/listas. Nada foi salvo. Pessoas: só nome (e cargo quando a tela mostra) de quem está fixo num papel.

Níveis: **próprios** = só os itens em que é responsável; **departamento** / **depto+subdeptos**; **próprios+abertos** = os próprios e os marcados "disponível para todos"; **todos**; **negado**; **sim/não** = interruptores.

## 0. Resumo em 10 linhas

1. **CRM (seção principal): só 3 papéis.** Administrador (grupo Administradores + Joaquim – Diretor, Abner Pereira – Coord. Tecnologia e Processos, Danila Silva – Diretora Financeiro, usuário "LogPromo" e usuário "Departamento – Tecnologia"), Comercial – SDR (grupo TIME COMERCIAL SDR + 2 usuários) e Comercial – Closer (departamento Comercial – Closer).
2. SDR: lê só os **próprios** contatos, mas adiciona/edita **todos**; lê/edita **todas** as empresas. Closer: tudo só nos **próprios**. Exportar/importar/excluir: só Administrador. Matriz completa por entidade, funil e etapa em §1.
3. **20 das 23 seções de Automação Inteligente não têm papel nenhum** (Compras, Compras 2.0, Contas a Pagar/Receber, RH, DP, Controladoria, Estoque, Tecnologia, Limpeza, Manuseio, Produtividade, Agentes IA…): na prática só administrador do portal entra. Quem trabalha nelas hoje é administrador ou não tem acesso.
4. As 5 seções com papel têm nomes de rascunho: Logística ("COORDENADOR – LOGÍSTICA" + 2 "Nome da função"), Artes ("LIBERADO ARTES", "TESTE ARTES 16/10", "Nome da função"), Gravação (1 "Nome da função"), Expedição ("JOAQUIM – DIRETOR", "TESTE JUCA"), Inteligência (1 "Nome da função" com 6 membros).
5. Formulários, Widgets, Fornecedores e "Soluções automatizadas" usam os papéis padrão (Administrador, Gerente, Presidente, Chefe, Prospecção) + "ADM/Compras/Financeiro" e "Comercial – Teste" em Fornecedores.
6. **Tarefas:** 3 papéis — Acesso total (Joaquim e Abner), Supervisor e Colaborador (padrão; a tela só mostra 1 usuário adicionado à mão). Colaborador pode delegar, atribuir a qualquer departamento, exportar e importar tarefas e criar fluxos e regras de automação nas próprias tarefas.
7. **Processos de usuário:** 8 processos (5 de 2019 com aprovação chefe → Diretor; 3 de 2025 só formulário: Contratação, Atualizar dados, Serviço Serigrafia) e 4 listas; quase vazios (0 a 2 itens visíveis). "Meus processos" do dono está vazio.
8. **Lead automático por telefonia:** as 5 linhas criam lead para **todas as chamadas (entrada e saída)** de número desconhecido, origem "Marketing | Whatsapp", fila por linha. É configuração da linha, não robô (§5.2).
9. CRM "Outras configurações": duplicidade ligada para Lead/Contato/Empresa; lead/contato/empresa/negócio "disponível para todos" por padrão; criação automática de contato/empresa/negócio na conversão ligada; lixeira ligada; e-mail para endereço fora do CRM cria **Contato** (§5.1).
10. Não lido nesta passada: permissões de pasta do Drive, permissões internas dos grupos de trabalho e a lista nominal do grupo Administradores do portal (§6).

## 1. CRM — papéis (CRM → Configurações → Permissões de acesso)


### Seção "CRM" (Contato, Empresa, Lead, Negócio, Orçamento, Fatura, SPAs fora das seções, Configurações)

Papéis e quem tem:

- **Administrador** (id 1): Administradores (grupo), Joaquim - Diretor (usuário), Abner Pereira (usuário), Danila Silva (usuário), LogPromo (usuário), Departamento - Tecnologia (usuário)
- **Comercial - SDR** (id 70): TIME | COMERCIAL | SDR (grupo de trabalho), Leandro - Gestor de Contas (usuário), Gabryelly Eduarda (usuário)
- **Comercial - Closer** (id 72): Comercial - Closer (departamento)

**Contato (`CONTACT`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | próprios | próprios |
| Adicionar | todos | todos | próprios |
| Editar | todos | todos | próprios |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |

**Empresa (`COMPANY`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | próprios |
| Adicionar | todos | todos | próprios |
| Editar | todos | todos | próprios |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |

**Lead (`LEAD`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | próprios |
| Adicionar | todos | todos | próprios |
| Editar | todos | todos | próprios |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Negócio · ✅ Emissão | Pedido (`DEAL_C30`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | próprios | próprios |
| Adicionar | todos | próprios | próprios |
| Editar | todos | próprios | próprios |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Negócio · ⚡ Visão 360º | Pedidos (`DEAL_C42`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | próprios | próprios |
| Adicionar | todos | todos | — |
| Editar | todos | todos | — |
| Editar como observador | — | — | — |
| Excluir | todos | todos | — |
| Exportar | todos | todos | — |
| Importar | todos | todos | — |
| Permitir formulário de visualização personalizado | 1 | 1 | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Negócio · ✨ Pós Venda (`DEAL`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Orçamento (`QUOTE`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | próprios | próprios |
| Adicionar | todos | — | próprios |
| Editar | todos | — | próprios |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Fatura (`SMART_INVOICE_C2`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Gestão | Resultados · Gestão | Objetivos (`DYNAMIC_1886_C924`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Gestão | Resultados · Plano de Cargos e Salários (`DYNAMIC_1886_C1162`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Gestão | Resultados · Avaliação (`DYNAMIC_1886_C1164`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Gestão | Resultados · Testes (`DYNAMIC_1886_C1166`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Follow Up | Orçamentos · Fluxo | Cadência | 01 (`DYNAMIC_1954_C998`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Follow Up | Orçamentos · Fluxo | Cadência | 02 (`DYNAMIC_1954_C1426`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Follow Up | Orçamentos · Fluxo | Cadência | 03 (`DYNAMIC_1954_C1428`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Follow Up | Orçamentos · Análise | Perfil | Comprador (`DYNAMIC_1954_C1430`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Comercial | SDR · Vendas | Mensal | SDR (`DYNAMIC_2010_C1290`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Comercial | SDR · Follow Up | SDR (`DYNAMIC_2010_C1310`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Comercial | SDR · Listagem | Empresas | Prospecção (`DYNAMIC_2010_C1312`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · ✅ Cot | Pronta Entrega | Liso (`DYNAMIC_2018_C1306`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · Cotação | Bonés (`DYNAMIC_2018_C1314`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · Cotação | Camisetas (`DYNAMIC_2018_C1316`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · Cotação | Eletrônicos (`DYNAMIC_2018_C1318`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · Cotação | Importados (`DYNAMIC_2018_C1320`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · ▶ Cot | Gravação (`DYNAMIC_2018_C1322`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · ⏱ Histórico | Cot | Produto (`DYNAMIC_2018_C1726`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotações | Comercial · ⏱ Histórico | Cot | Gravação (`DYNAMIC_2018_C1728`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Cotação | Gravação | Comercial · Novo Pipeline (`DYNAMIC_2034_C1332`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Item | Negócio · ✅ Item | Negócio (`DYNAMIC_2054_C1372`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Item | Negócio · ⚡ Visão 360º | Item (`DYNAMIC_2054_C1722`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Negócio Distribuído | Filiais / PAS · Separação | Filial (`DYNAMIC_2274_C1744`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Editar como observador | — | — | — |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | sim | sim | sim |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Automações | Execuções (`DYNAMIC_2280_C1754`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Valor nas etapas de kanban | sim | sim | sim |

**Item | Orçamento (`DYNAMIC_2284_C1756`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | todos | todos |
| Adicionar | todos | todos | todos |
| Editar | todos | todos | todos |
| Excluir | todos | todos | todos |
| Exportar | todos | todos | todos |
| Importar | todos | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | sim | sim | sim |
| Mover para a etapa | ANY | ANY | ANY |

**Plano de vendas (`SALETARGET`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | todos | — | — |
| Editar | 1 | — | — |

**Exceções (`EXCLUSION`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Ler | 1 | — | — |
| Editar | 1 | — | — |

**Análise de conversa e scripts de vendas com IA (`CCA`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Visualizar configurações | 1 | — | — |
| Editar configurações | 1 | — | — |

**Vendas recorrentes (`RS`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Visualizar configurações | 1 | — | — |
| Editar configurações | 1 | — | — |

**Histórico (`EVENT`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Visualizar | 1 | 1 | 1 |

**Preferências de CRM (`CONFIG`)**

| Ação | Administrador | Comercial - SDR | Comercial - Closer |
|---|---|---|---|
| Gerenciar pipelines | — | — | — |
| Gerenciar etapas | — | — | — |
| Gerenciar campos | — | — | — |
| Excluir campos | — | — | — |
| Gerenciar layout do formulário do item do CRM | — | — | — |
| Gerenciar fluxos de trabalho | — | — | — |
| Gerenciar Automações Inteligentes de Processos | — | — | — |
| O usuário pode editar preferências | 1 | — | — |


## 2. Permissões de cada seção de Automação Inteligente de Processos e dos outros blocos do menu


### Formulários de CRM (menu webform)

Papéis e quem tem:

- **Administrador** (id 24): Administradores (grupo), Departamento - Tecnologia (usuário)
- **Gerente** (id 32): Tecnologia e Processos (departamento)
- **Presidente executivo** (id 40): (ninguém)
- **Chefe do departamento** (id 44): (ninguém)
- **Prospecção** (id 48): (ninguém)

**Formulário de CRM (`WEBFORM`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | Prospecção |
|---|---|---|---|---|---|
| Ler | 1 | 1 | 1 | 1 | — |
| Editar | 1 | 1 | 1 | 1 | — |

**Configurações do formulário de CRM (`WEBFORM_CONFIG`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | Prospecção |
|---|---|---|---|---|---|
| O usuário pode editar preferências | 1 | 1 | — | — | 1 |


### Widgets do site (menu button)

Papéis e quem tem:

- **Administrador** (id 26): Administradores (grupo), Departamento - Tecnologia (usuário)
- **Gerente** (id 34): Tecnologia e Processos (departamento)
- **Presidente executivo** (id 42): (ninguém)
- **Chefe do departamento** (id 46): (ninguém)
- **Prospecção** (id 50): (ninguém)

**Widget do site (`BUTTON`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | Prospecção |
|---|---|---|---|---|---|
| Ler | 1 | 1 | 1 | 1 | — |
| Editar | 1 | 1 | 1 | 1 | — |

**Configurações de widget do site (`BUTTON_CONFIG`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | Prospecção |
|---|---|---|---|---|---|
| O usuário pode editar preferências | 1 | 1 | — | — | 1 |


### Fornecedores (menu contractor)

Papéis e quem tem:

- **Administrador** (id 56): Administradores (grupo), Hernanne - Free TI (usuário), Departamento - Tecnologia (usuário)
- **Gerente** (id 58): Tecnologia e Processos (departamento)
- **Presidente executivo** (id 60): (ninguém)
- **Chefe do departamento** (id 62): (ninguém)
- **ADM/Compas/Financeiro** (id 64): Arte - Criação (Design) (departamento)
- **Prospecção** (id 66): (ninguém)
- **Comercial - Teste** (id 68): Teste Comercial (usuário)

**Contato do fornecedor (`CONTACT_C6`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | ADM/Compas/Financeiro | Prospecção | Comercial - Teste |
|---|---|---|---|---|---|---|---|
| Ler | todos | todos | todos | todos | todos | todos | — |
| Adicionar | todos | todos | todos | todos | todos | todos | — |
| Editar | todos | todos | todos | todos | todos | próprios | — |
| Excluir | todos | todos | todos | todos | — | próprios | — |
| Exportar | todos | — | todos | todos | — | próprios | — |
| Importar | todos | — | todos | todos | — | próprios | — |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

**Fornecedor (`COMPANY_C8`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | ADM/Compas/Financeiro | Prospecção | Comercial - Teste |
|---|---|---|---|---|---|---|---|
| Ler | todos | todos | todos | todos | todos | todos | próprios |
| Adicionar | todos | todos | todos | todos | todos | todos | — |
| Editar | todos | todos | todos | todos | todos | próprios | próprios |
| Excluir | todos | todos | todos | todos | todos | próprios | — |
| Exportar | todos | — | todos | todos | todos | próprios | — |
| Importar | todos | — | todos | todos | todos | próprios | — |
| Permitir formulário de visualização personalizado | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

**Seção de Fornecedores (`CONTRACTOR_CONFIG`)**

| Ação | Administrador | Gerente | Presidente executivo | Chefe do departamento | ADM/Compas/Financeiro | Prospecção | Comercial - Teste |
|---|---|---|---|---|---|---|---|
| O usuário pode editar preferências | 1 | 1 | — | — | — | 1 | — |


### Compras (menu 36)

Nenhum papel configurado nesta seção (35 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Gestão | Compras (Compras | Fabricado | Liso); Gestão | Compras (Compras | Pronta Entrega | Liso); Gestão | Compras (Compras | Fabricado | Personalizado); Gestão | Compras (Visão 360º | Compras); Gestão | Compras (O.S | Gravação | Pronta Entrega | Liso); Suprimentos | Compras (Solicitações | Compra | Insumos); Suprimentos | Compras (Cotação | Insumos); Suprimentos | Compras (Cotação | Insumos | Fabricados); Suprimentos | Compras (Compra | Insumos | Pronta Entrega); Suprimentos | Compras (Compra | Insumos | Fabricado); Acompanhamentos | Compras (Fabricação | Produto | Personalizado); Acompanhamentos | Compras (Fabricação | Produto | Liso); Acompanhamentos | Compras (Fabricação | Insumos); Acompanhamentos | Compras (Status | Pedidos | XBZ); Acompanhamentos | Compras (Status | Pedidos | Spot); Acompanhamentos | Compras (Status | Pedidos | Asia Import); Acompanhamentos | Compras (Status | Pedido | Pronta Entrega | Liso); Ordem | Serviço (Ordem Serviço | Fabricação); Ordem | Serviço (Fluxo | Ordem de Serviço); Ordem | Serviço (Ordem de Serviço | Gravação); Prospecção | Fornecedores (Validação | Fornecedores); Prospecção | Fornecedores (Prospecção | Fornecedores); Cotação | Compras (Planejamento | Compras); Cotação | Compras (Cotação | Pronta Entrega | Liso); Cotação | Compras (Cotação | Fabricado | Personalizado); Cotação | Compras (Cotação | Fabricado | Liso); Cotação | Compras (Visão 360º | Cotação); Cotação | Compras (Cotação | Gravação); Cotação | Compras (Planejamento | Fechamento | O.S); Cotações | Fornecedores (Cotação | Fornecedores); Cotações | Fornecedores (Histórico | Cotações | Fornecedores); Cotações | Fornecedores (Cotação | Gravação); Cotações | Fornecedores (Visão 360º | Cotações); Histórico; Solução automatizada "Compras"


### Contas a Pagar (menu 38)

Nenhum papel configurado nesta seção (24 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Contas a Pagar | Diário (✅ Contas | Pagar | PIX); Contas a Pagar | Diário (✅ Contas | Pagar | Boletos); Contas a Pagar | Diário (⏱ Histórico | Pagamentos); Contas a Pagar | Diário (⚡ Solicitações | Pagamento | PIX); Contas a Pagar | Diário (⛔ Pendências); Auditoria | Saídas (Auditoria | Folha | Pagamento); Auditoria | Saídas (Auditoria | Fretes); Auditoria | Saídas (Auditoria | Acerto | Gravações); Auditoria | Saídas (Auditoria | Pagamentos | Fornecedores); Auditoria | Saídas (Auditoria | Remuneração Variável); Auditoria | Saídas (Auditoria | Vale Transporte); Auditoria | Saídas (Auditoria | Lalamove); Auditoria | Saídas (Auditoria | Melhor Envio); Auditoria | Saídas (Auditoria | INSS); Auditoria | Saídas (Auditoria | FGTS); Auditoria | Saídas (Auditoria | Simples); Créditos | Fornecedores (Créditos | XBZ); Contas a Pagar | Futuro (Boletos a Vencer); Contas a Pagar | Futuro (Impostos a Vencer); Contas a Pagar | Futuro (Contas | Pagar | Futuras); Gestão | Contas | Pagar (Novo Pipeline); Contas a Pagar Exemplo (Pipeline padrão); Histórico; Solução automatizada "Contas a Pagar"


### Logística (menu 40)

Papéis e quem tem:

- **COORDENADOR - LOGÍSTICA** (id 76): Andressa Galvão (usuário)
- **Nome da função** (id 92): Gabryelly Eduarda (usuário)
- **Nome da função** (id 94): Gabryelly Eduarda (usuário)

**Cotações | Log · ✅ Cotações | Log (`DYNAMIC_1218_C188`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | todos | — |
| Adicionar | — | todos | — |
| Editar | — | todos | — |
| Editar como observador | — | — | — |
| Excluir | — | todos | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | sim | — |
| Mover para a etapa | — | ANY | — |

**Cotações | Log · ⏱ Histórico (`DYNAMIC_1218_C1652`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Cotações | Log · ⛔ Pendências (`DYNAMIC_1218_C1672`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Coletas | Log · ✅ Coleta | Transportadoras (`DYNAMIC_1222_C190`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Coletas | Log · ⚡ Programar | Coletas (`DYNAMIC_1222_C202`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Coletas | Log · ▶ Coleta | Motorista Terceirizado (`DYNAMIC_1222_C1654`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Coletas | Log · ⏱ Histórico (`DYNAMIC_1222_C1658`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Coletas | Log · ⛔ Pendências (`DYNAMIC_1222_C1674`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Pagamentos | Log · Solicitações | Pagamento | Logística (`DYNAMIC_1226_C192`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Pagamentos | Log · Histórico | Pagamentos | Log (`DYNAMIC_1226_C1048`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Acompanhamentos | Log · ✅ Acompanhamento | Transportadoras (`DYNAMIC_1230_C194`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | todos |
| Adicionar | — | — | todos |
| Editar | — | — | todos |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | ANY |

**Acompanhamentos | Log · Acompanhamento | Automático | API | Transportadoras (`DYNAMIC_1230_C880`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Acompanhamentos | Log · Acompanhamento | Manual | Transportadoras (`DYNAMIC_1230_C882`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Acompanhamentos | Log · ⏱ Histórico (`DYNAMIC_1230_C1656`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Acompanhamentos | Log · ⛔ Pendências (`DYNAMIC_1230_C1676`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Entregas | Log · ✅ Seleção | Entrega (`DYNAMIC_1234_C212`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Entregas | Log · Entrega | Transportadora (`DYNAMIC_1234_C214`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Entregas | Log · Entrega | Motorista Terceirizado (`DYNAMIC_1234_C216`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Entregas | Log · Validação | Motorista Terceirizado (`DYNAMIC_1234_C218`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Entregas | Log · ⏱ Histórico (`DYNAMIC_1234_C1694`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Entregas | Log · ⛔ Pendências (`DYNAMIC_1234_C1696`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Planejamentos | Log · ✅ Planejamento | Transporte (`DYNAMIC_1452_C424`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Planejamentos | Log · Visão 360º | Logística (`DYNAMIC_1452_C1208`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Planejamentos | Log · ⏱ Histórico | Cotação (`DYNAMIC_1452_C1746`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Planejamentos | Log · Transportadora | Pre-Selecionada (`DYNAMIC_1452_C1748`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Lalamove · ✅ Lalamove | Automático (`DYNAMIC_1690_C730`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Lalamove · ⚡ Agendamentos | Lalamove (`DYNAMIC_1690_C876`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Lalamove · ⏱ Histórico (`DYNAMIC_1690_C878`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Lalamove · ▶ Lalamove | Manual (`DYNAMIC_1690_C1406`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Validação | Transporte · Validação | Transportadora (`DYNAMIC_1810_C836`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Validação | Transporte · Validação | Motorista | Terceirizado (`DYNAMIC_1810_C1368`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | todos | — | — |
| Importar | todos | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | sim | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Histórico (`AS_EVENT_40`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Visualizar | 1 | 1 | — |

**Solução automatizada "Logística" (`AS_CONFIG_40`)**

| Ação | COORDENADOR - LOGÍSTICA | Nome da função | Nome da função |
|---|---|---|---|
| Gerenciar pipelines | — | — | — |
| Gerenciar etapas | — | — | — |
| Gerenciar campos | — | — | — |
| Excluir campos | — | — | — |
| Gerenciar layout do formulário do item do CRM | — | — | — |
| Gerenciar fluxos de trabalho | — | — | — |
| Gerenciar Automações Inteligentes de Processos | — | — | — |
| O usuário pode editar preferências | — | — | — |


### RH | Gestão de Talentos (menu 42)

Nenhum papel configurado nesta seção (31 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Banco | Talentos (Novo Pipeline); Recrutamento (Recrutamento); Recrutamento (Processo | Seletivo | Fase 4); Recrutamento (Testes | Seleção); Recrutamento (Processo | Seletivo | Fase 1); Recrutamento (Processo | Seletivo | Fase 2); Recrutamento (Processo | Seletivo | Fase 3); Gestão | Desenvolvimento (Avaliação | Desempenho); Gestão | Desenvolvimento (Plano | Desenvolvimento | Pessoal); Gestão | Desenvolvimento (Plano | Desenvolvimento | Liderança); Gestão | Desenvolvimento (Avaliação | Experiência | 15 Dias); Gestão | Desenvolvimento (Avaliação | Experiência | 30 Dias); Gestão | Desenvolvimento (Avaliação | Experiência | 60 Dias); Gestão | Desenvolvimento (Avaliação | Experiência | 90 Dias); Onboarding (Treinamento | Telefonia); Onboarding (Treinamento | Gmail); Onboarding (Treinamento | PC e Rede); Onboarding (Treinamento | Whaticket); Onboarding (Treinamento | Departamentos | Empresa); Onboarding (Treinamento | Tarefas e Rotinas | Específico Vaga); Onboarding (Treinamento | Tarefas e Rotinas | Departamento); Onboarding (Treinamento | Fluxograma | Empresa); Onboarding (Treinamento | Quem Somos); Onboarding (Tour | Empresa); Onboarding (Treinamento | Bitrix24); Treinamento (Novo Pipeline); Endomarketing (Novo Pipeline); Portal | Colaborador (Novo Pipeline); Gestão | Disciplinar (Novo Pipeline); Histórico; Solução automatizada "RH | Gestão de Talentos"


### Artes (menu 44)

Papéis e quem tem:

- **LIBERADO ARTES** (id 82): Heloisa Santos (usuário), Camile Araújo (usuário), Matheus Santos (usuário)
- **TESTE ARTES 16/10** (id 84): Heloisa Santos (usuário), Camile Araújo (usuário), Matheus Santos (usuário)
- **Nome da função** (id 86): Matheus Santos (usuário)

**Artes | Criação · ✅ Artes | Criação | Coordenação (`DYNAMIC_1114_C52`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | todos | — | — |
| Adicionar | todos | — | — |
| Editar | todos | — | — |
| Editar como observador | — | — | — |
| Excluir | todos | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | 1 | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | sim | — | — |
| Mover para a etapa | ANY | — | — |

**Artes | Criação · ✳ Artes | Criação | Designer (`DYNAMIC_1114_C56`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | — | todos | — |
| Adicionar | — | todos | — |
| Editar | — | todos | — |
| Editar como observador | — | — | — |
| Excluir | — | todos | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | 1 | — |
| Regras de automação | — | sim | — |
| Valor nas etapas de kanban | — | sim | — |
| Mover para a etapa | — | ANY | — |

**Artes | Criação · ⏱ Histórico (`DYNAMIC_1114_C1376`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | todos | todos | — |
| Adicionar | todos | todos | — |
| Editar | todos | todos | — |
| Editar como observador | — | — | — |
| Excluir | todos | todos | — |
| Exportar | todos | todos | — |
| Importar | todos | todos | — |
| Permitir formulário de visualização personalizado | 1 | 1 | — |
| Regras de automação | sim | sim | — |
| Valor nas etapas de kanban | sim | sim | — |
| Mover para a etapa | ANY | ANY | — |

**Artes | Criação · ⛔ Pendências (`DYNAMIC_1114_C1698`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | todos | todos | — |
| Adicionar | todos | todos | — |
| Editar | todos | todos | — |
| Editar como observador | — | — | — |
| Excluir | todos | todos | — |
| Exportar | todos | todos | — |
| Importar | todos | todos | — |
| Permitir formulário de visualização personalizado | 1 | 1 | — |
| Regras de automação | sim | sim | — |
| Valor nas etapas de kanban | sim | sim | — |
| Mover para a etapa | ANY | ANY | — |

**Fechamento | O.S · ✅ Fechamento | O.S (`DYNAMIC_1118_C54`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | — | — | todos |
| Adicionar | — | — | todos |
| Editar | — | — | todos |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | ANY |

**Fechamento | O.S · ⛔ Pendências (`DYNAMIC_1118_C1268`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Fechamento | O.S · ⏱ Histórico (`DYNAMIC_1118_C1462`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | todos | todos | — |
| Adicionar | todos | todos | — |
| Editar | todos | todos | — |
| Editar como observador | — | — | — |
| Excluir | todos | todos | — |
| Exportar | todos | todos | — |
| Importar | todos | todos | — |
| Permitir formulário de visualização personalizado | 1 | 1 | — |
| Regras de automação | sim | sim | — |
| Valor nas etapas de kanban | sim | sim | — |
| Mover para a etapa | ANY | ANY | — |

**Ficha | Técnica | Artes | Fechamento · Novo Pipeline (`DYNAMIC_2042_C1336`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Ler | — | — | — |
| Adicionar | — | — | — |
| Editar | — | — | — |
| Editar como observador | — | — | — |
| Excluir | — | — | — |
| Exportar | — | — | — |
| Importar | — | — | — |
| Permitir formulário de visualização personalizado | — | — | — |
| Regras de automação | — | — | — |
| Valor nas etapas de kanban | — | — | — |
| Mover para a etapa | — | — | — |

**Histórico (`AS_EVENT_44`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Visualizar | 1 | 1 | 1 |

**Solução automatizada "Artes" (`AS_CONFIG_44`)**

| Ação | LIBERADO ARTES | TESTE ARTES 16/10 | Nome da função |
|---|---|---|---|
| Gerenciar pipelines | — | — | — |
| Gerenciar etapas | — | — | — |
| Gerenciar campos | — | — | — |
| Excluir campos | — | — | — |
| Gerenciar layout do formulário do item do CRM | — | — | — |
| Gerenciar fluxos de trabalho | — | — | — |
| Gerenciar Automações Inteligentes de Processos | — | — | — |
| O usuário pode editar preferências | — | — | — |


### Controladoria (menu 48)

Nenhum papel configurado nesta seção (23 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Centro | Custos (Custos | Negócio); Centro | Custos (Custos | Item); Centro | Custos (Custos | Logística); Centro | Custos (Custos | Transportadoras); Centro | Custos (Custos | Produtos | Revenda); Centro | Custos (Custos | Embalagens); Centro | Custos (Custos | Gravação); Centro | Custos (Custos | Tecnologias); Centro | Custos (Custos | Produtos | Insumos); Plano de Contas (Novo Pipeline); Conciliação | Bancária (Contas | Pagar); Conciliação | Bancária (Contas | Receber); Jurídico (Novo Pipeline); Contabilidade (Novo Pipeline); Gestão | Notas Fiscais (NF | Entrada | Brasil Marcas | Matriz); Gestão | Notas Fiscais (NF | Entrada | Filial); Gestão | Notas Fiscais (NF | Faturamento | Brasil Marcas | Matriz); Gestão | Notas Fiscais (NF | Faturamento | Brasil Marcas | Filial); Gestão | Notas Fiscais (NF | Faturamento | Joaquim Rosa); Gestão | Notas Fiscais (NF | Faturamento | João Rosa); Controle | Patrimônio (Novo Pipeline); Histórico; Solução automatizada "Controladoria"


### Estoque Triagem - Excluir (menu 50)

Nenhum papel configurado nesta seção (26 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Compras | Estoque/Triagem (Trocas | XBZ); Compras | Estoque/Triagem (Devoluções | XBZ); Compras | Estoque/Triagem (Trocas | Geral); Compras | Estoque/Triagem (Devoluções | Geral); Estoque | Entrada (Entrada | Suprimentos); Estoque | Entrada (Entrada | Estoque | Liso); Estoque | Entrada (Entrada | Revenda | Liso); Estoque | Entrada (Entrada | Revenda | Personalizado); Estoque | Entrada (Entrada | Classificação); Estoque | Entrada (Visão 360º | Estoque); Triagem (Triagem); Triagem (Conserto | Interno); Triagem (Liberação | Gravação); Triagem (Visão 360º | Triagem); Estoque | Saída (Novo Pipeline); Trocas | Devoluções (Trocas | XBZ); Trocas | Devoluções (Trocas | Geral); Trocas | Devoluções (Devoluções | XBZ); Trocas | Devoluções (Devoluções | Geral); REQ | Materiais | Estoque/Triagem (Requisições | Revenda | Liso); REQ | Materiais | Estoque/Triagem (Requisições | Suprimentos); REQ | Materiais | Estoque/Triagem (Requisições | Revenda | Personalizado); REQ | Materiais | Estoque/Triagem (Visão 360º | Requisições); Ficha | Técnica | Triagem (Novo Pipeline); Histórico; Solução automatizada "Estoque Triagem - Excluir"


### Gravação (menu 52)

Papéis e quem tem:

- **Nome da função** (id 88): Tecnologia e Processos (departamento)

**Fiber | Laser · Studio | FB01 (`DYNAMIC_1284_C262`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fiber | Laser · Studio | FB02 (`DYNAMIC_1284_C1078`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fiber | Laser · Studio | FB03 (`DYNAMIC_1284_C1080`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fiber | Laser · Studio | FB04 (`DYNAMIC_1284_C1082`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fiber | Laser · ✅ Planejamento | Fiber | Laser (`DYNAMIC_1284_C1112`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fiber | Laser · ⛔ Pendências (`DYNAMIC_1284_C1740`)**

| Ação | Nome da função |
|---|---|
| Ler | todos |
| Adicionar | todos |
| Editar | todos |
| Editar como observador | — |
| Excluir | todos |
| Exportar | todos |
| Importar | todos |
| Permitir formulário de visualização personalizado | 1 |
| Regras de automação | sim |
| Valor nas etapas de kanban | sim |
| Mover para a etapa | ANY |

**Fiber | Laser · ⏱ Histórico (`DYNAMIC_1284_C1742`)**

| Ação | Nome da função |
|---|---|
| Ler | todos |
| Adicionar | todos |
| Editar | todos |
| Editar como observador | — |
| Excluir | todos |
| Exportar | todos |
| Importar | todos |
| Permitir formulário de visualização personalizado | 1 |
| Regras de automação | sim |
| Valor nas etapas de kanban | sim |
| Mover para a etapa | ANY |

**Laser | CO2 · Studio | LC01 (`DYNAMIC_1288_C264`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Laser | CO2 · Studio | LC02 (`DYNAMIC_1288_C1086`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Laser | CO2 · Planejamento | Laser CO2 (`DYNAMIC_1288_C1344`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Laser | UV · Studio | LUV01 (`DYNAMIC_1292_C266`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Laser | UV · Planejamento | Laser UV (`DYNAMIC_1292_C1346`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · ✅ Planejamento | Silk | Têxtil (`DYNAMIC_1296_C268`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST02 (`DYNAMIC_1296_C760`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST03 (`DYNAMIC_1296_C762`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST04 (`DYNAMIC_1296_C764`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST05 (`DYNAMIC_1296_C1100`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST06 (`DYNAMIC_1296_C1102`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST07 (`DYNAMIC_1296_C1104`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST08 (`DYNAMIC_1296_C1106`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST09 (`DYNAMIC_1296_C1108`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · Studio | ST01 (`DYNAMIC_1296_C1660`)**

| Ação | Nome da função |
|---|---|
| Ler | todos |
| Adicionar | todos |
| Editar | todos |
| Editar como observador | — |
| Excluir | todos |
| Exportar | todos |
| Importar | todos |
| Permitir formulário de visualização personalizado | 1 |
| Regras de automação | sim |
| Valor nas etapas de kanban | sim |
| Mover para a etapa | ANY |

**Silk | Têxtil · ⏱ Histórico (`DYNAMIC_1296_C1664`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Têxtil · ⛔ Pendências (`DYNAMIC_1296_C1690`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Planejamento | Silk | Vinílico/UV | Plano (`DYNAMIC_1300_C270`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Studio | SVP01 (`DYNAMIC_1300_C1114`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Studio | SVP02 (`DYNAMIC_1300_C1116`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Studio | SVP03 (`DYNAMIC_1300_C1118`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Studio | SVP04 (`DYNAMIC_1300_C1340`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Plano · Studio | SVP05 (`DYNAMIC_1300_C1342`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Studio | SVR01 (`DYNAMIC_1304_C272`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Studio | SVR02 (`DYNAMIC_1304_C1088`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Studio | SVR03 (`DYNAMIC_1304_C1090`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Studio | SVR04 (`DYNAMIC_1304_C1092`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Studio | SVR05 (`DYNAMIC_1304_C1094`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Vinílico/UV | Rotativo · Planejamento | Silk | Vinílico/UV | Rotativo (`DYNAMIC_1304_C1110`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Tampografia · Studio | TP01 (`DYNAMIC_1308_C274`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Tampografia · Studio | TP02 (`DYNAMIC_1308_C1120`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Tampografia · Studio | TP03 (`DYNAMIC_1308_C1122`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Tampografia · Studio | TP04 (`DYNAMIC_1308_C1124`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Tampografia · ✅ Planejamento | Tampografia (`DYNAMIC_1308_C1126`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Hot Stamping · Planejamento | Hot Stamping (`DYNAMIC_1312_C276`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Hot Stamping · Studio | HS01 (`DYNAMIC_1312_C1128`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Compras | Gravação · Novo Pipeline (`DYNAMIC_1366_C306`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**DTF | Têxtil · Impressão | DTF | Têxtil (`DYNAMIC_1698_C766`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Gravação | Telas | Clichês · Gravação | Telas (`DYNAMIC_1702_C768`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Gravação | Telas | Clichês · Gravação | Cliché (`DYNAMIC_1702_C802`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Gravação | Telas | Clichês · Planejamento | Telas (`DYNAMIC_1702_C1358`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Gravação | Telas | Clichês · Planejamento | Clichês (`DYNAMIC_1702_C1360`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**REQ | Materiais | Gravação · Novo Pipeline (`DYNAMIC_1756_C786`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**DTF | UV · Impressão | DTF | UV (`DYNAMIC_1778_C796`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Silk Têxtil (`DYNAMIC_1958_C1000`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Silk | Vinílico | Plano (`DYNAMIC_1958_C1004`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Silk | UV | Plano (`DYNAMIC_1958_C1006`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Silk | Vinílico | Rotativo (`DYNAMIC_1958_C1008`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Silk | UV | Rotativo (`DYNAMIC_1958_C1010`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Fiber | Laser (`DYNAMIC_1958_C1012`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Fiber | Laser | Rotativo (`DYNAMIC_1958_C1014`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Laser | CO2 (`DYNAMIC_1958_C1016`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Laser | CO2 | Rotativo (`DYNAMIC_1958_C1018`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Laser | UV (`DYNAMIC_1958_C1020`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Laser | UV | Rotativo (`DYNAMIC_1958_C1022`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Laser | UV | Rotativo (`DYNAMIC_1958_C1024`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Tampografia (`DYNAMIC_1958_C1026`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Hot Stamping (`DYNAMIC_1958_C1028`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | DTF | Têxtil (`DYNAMIC_1958_C1030`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | DTF | UV (`DYNAMIC_1958_C1032`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Sublimação (`DYNAMIC_1958_C1034`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Ficha | Técnica | Gravação · Ficha Técnica | Gravação | Telas (`DYNAMIC_1958_C1038`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Planejamento | Prensa Térmica (`DYNAMIC_1970_C1132`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-01 (`DYNAMIC_1970_C1134`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-02 (`DYNAMIC_1970_C1136`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-03 (`DYNAMIC_1970_C1138`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-04 (`DYNAMIC_1970_C1140`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-05 (`DYNAMIC_1970_C1142`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-06 (`DYNAMIC_1970_C1144`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-07 (`DYNAMIC_1970_C1146`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-08 (`DYNAMIC_1970_C1148`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-09 (`DYNAMIC_1970_C1150`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-10 (`DYNAMIC_1970_C1152`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Prensa Térmica · Studio | PRT-11 (`DYNAMIC_1970_C1154`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Corte | Mídia · Studio | CM01 (`DYNAMIC_1974_C1156`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Corte | Mídia · Studio | CM02 (`DYNAMIC_1974_C1160`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Corte | Mídia · Studio | CM03 (`DYNAMIC_1974_C1188`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Corte | Mídia · Planejamento | Corte | Mídia (`DYNAMIC_1974_C1348`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Sublimação | Caneca · Studio | SC01 (`DYNAMIC_1978_C1158`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Sublimação | Caneca · Studio | SC02 (`DYNAMIC_1978_C1216`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Sublimação | Caneca · Planejamento | Sublimação | Caneca (`DYNAMIC_1978_C1352`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Silk | Decalque | Studio | SD01 (`DYNAMIC_1988_C1172`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Aplicação | Decalque | Studio | AP01 (`DYNAMIC_1988_C1174`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Forno | Decalque | FN01 (`DYNAMIC_1988_C1176`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Forno | Decalque | FN02 (`DYNAMIC_1988_C1178`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Forno | Decalque | FN03 (`DYNAMIC_1988_C1180`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Forno | Decalque | FN04 (`DYNAMIC_1988_C1182`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Aplicação | Decalque | Studio | AP02 (`DYNAMIC_1988_C1186`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Decalque | Forno · Planejamento | Decalque | Forno (`DYNAMIC_1988_C1354`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Aplicação | Mídia · Studio | AP01 (`DYNAMIC_1992_C1210`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Aplicação | Mídia · Studio | AP02 (`DYNAMIC_1992_C1212`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Aplicação | Mídia · Studio | AP03 (`DYNAMIC_1992_C1214`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Aplicação | Mídia · Planejamento | Aplicação | DTF-UV / Decalque (`DYNAMIC_1992_C1350`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Decalque · Planejamento | Silk | Decalque (`DYNAMIC_2050_C1356`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Silk | Decalque · Studio | SD01 (`DYNAMIC_2050_C1362`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Histórico (`AS_EVENT_52`)**

| Ação | Nome da função |
|---|---|
| Visualizar | 1 |

**Solução automatizada "Gravação" (`AS_CONFIG_52`)**

| Ação | Nome da função |
|---|---|
| Gerenciar pipelines | — |
| Gerenciar etapas | — |
| Gerenciar campos | — |
| Excluir campos | — |
| Gerenciar layout do formulário do item do CRM | — |
| Gerenciar fluxos de trabalho | — |
| Gerenciar Automações Inteligentes de Processos | — |
| O usuário pode editar preferências | — |


### Tecnologia | Processos (menu 54)

Nenhum papel configurado nesta seção (16 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Criação | Acessos (Criação | Gmail); Criação | Acessos (Criação | Bitrix24); Criação | Acessos (Criação | Whaticket); Criação | Acessos (Criação | Acesso | PC); Criação | Acessos (Criação | Ponto | Digital); Gestão | Acessos (Novo Pipeline); Auditoria | Acessos (Auditoria | Computador); Auditoria | Acessos (Auditoria | Celular | Corporativo); Auditoria | Acessos (Auditoria | Aplicações | Comunicação); Manutenção | Infra | Tecnologia (Rotina | Backup); Pagamentos | Tecnologia e Processos (Novo Pipeline); Compras | Tecnologia e Processos (Novo Pipeline); Modelagem | Concorrentes (Novo Pipeline); Gravação (Pipeline Padrão); Histórico; Solução automatizada "Tecnologia | Processos"


### Expedição (menu 56)

Papéis e quem tem:

- **JOAQUIM - DIRETOR** (id 78): Joaquim - Diretor (usuário)
- **TESTE JUCA** (id 80): Joaquim - Diretor (usuário)

**Expedição | Entradas · ✅ Recebimento (`DYNAMIC_1502_C474`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | — | todos |
| Adicionar | — | todos |
| Editar | — | todos |
| Editar como observador | — | — |
| Excluir | — | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | — | 1 |
| Regras de automação | — | sim |
| Valor nas etapas de kanban | — | sim |
| Mover para a etapa | — | ANY |

**Expedição | Entradas · ⏱ Histórico (`DYNAMIC_1502_C1474`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Expedição | Entradas · ⛔ Pendências (`DYNAMIC_1502_C1702`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Expedição | Saídas · Despachar | Material (`DYNAMIC_1506_C476`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | — | — |
| Adicionar | — | — |
| Editar | — | — |
| Editar como observador | — | — |
| Excluir | — | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | — | — |
| Regras de automação | — | — |
| Valor nas etapas de kanban | — | — |
| Mover para a etapa | — | — |

**Expedição | Saídas · ⏱ Histórico (`DYNAMIC_1506_C1046`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | — | — |
| Adicionar | — | — |
| Editar | — | — |
| Editar como observador | — | — |
| Excluir | — | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | — | — |
| Regras de automação | — | — |
| Valor nas etapas de kanban | — | — |
| Mover para a etapa | — | — |

**Expedição | Saídas · Coletas | Expedição (`DYNAMIC_1506_C1476`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Expedição | Saídas · ⛔ Pendências (`DYNAMIC_1506_C1704`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Expedição | Saídas · Despachar | Material | Filial (`DYNAMIC_1506_C1752`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Box | Expedição | Saídas · Box | Saída | Exp | 01/08 (`DYNAMIC_1510_C478`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | — |
| Adicionar | todos | — |
| Editar | todos | — |
| Editar como observador | — | — |
| Excluir | todos | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | 1 | — |
| Regras de automação | sim | — |
| Valor nas etapas de kanban | sim | — |
| Mover para a etapa | ANY | — |

**Box | Expedição | Saídas · Box | Manuseio | Expedição (`DYNAMIC_1510_C960`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | — | — |
| Adicionar | — | — |
| Editar | — | — |
| Editar como observador | — | — |
| Excluir | — | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | — | — |
| Regras de automação | — | — |
| Valor nas etapas de kanban | — | — |
| Mover para a etapa | — | — |

**Box | Expedição | Saídas · Box | Saída | Exp | 09/16 (`DYNAMIC_1510_C1044`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | — | — |
| Adicionar | — | — |
| Editar | — | — |
| Editar como observador | — | — |
| Excluir | — | — |
| Exportar | — | — |
| Importar | — | — |
| Permitir formulário de visualização personalizado | — | — |
| Regras de automação | — | — |
| Valor nas etapas de kanban | — | — |
| Mover para a etapa | — | — |

**Box | Expedição | Saídas · Visão 360º | Box | Expedição (`DYNAMIC_1510_C1202`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | — |
| Adicionar | todos | — |
| Editar | todos | — |
| Editar como observador | — | — |
| Excluir | todos | — |
| Exportar | todos | — |
| Importar | todos | — |
| Permitir formulário de visualização personalizado | 1 | — |
| Regras de automação | sim | — |
| Valor nas etapas de kanban | sim | — |
| Mover para a etapa | ANY | — |

**Box | Expedição | Saídas · ⏱ Histórico (`DYNAMIC_1510_C1710`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Box | Expedição | Saídas · ⛔ Pendências (`DYNAMIC_1510_C1712`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Ler | todos | todos |
| Adicionar | todos | todos |
| Editar | todos | todos |
| Editar como observador | — | — |
| Excluir | todos | todos |
| Exportar | todos | todos |
| Importar | todos | todos |
| Permitir formulário de visualização personalizado | 1 | 1 |
| Regras de automação | sim | sim |
| Valor nas etapas de kanban | sim | sim |
| Mover para a etapa | ANY | ANY |

**Histórico (`AS_EVENT_56`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Visualizar | 1 | 1 |

**Solução automatizada "Expedição" (`AS_CONFIG_56`)**

| Ação | JOAQUIM - DIRETOR | TESTE JUCA |
|---|---|---|
| Gerenciar pipelines | — | — |
| Gerenciar etapas | — | — |
| Gerenciar campos | — | — |
| Excluir campos | — | — |
| Gerenciar layout do formulário do item do CRM | — | — |
| Gerenciar fluxos de trabalho | — | — |
| Gerenciar Automações Inteligentes de Processos | — | — |
| O usuário pode editar preferências | — | — |


### Departamento Pessoal (menu 58)

Nenhum papel configurado nesta seção (27 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Férias (Solicitação | Férias); Férias (Gestão | Férias); Controle | Jornada (Extrair | Info | Ponto); Controle | Jornada (Sincronizar | Informações | Bitrix); Controle | Jornada (Gestão | Atestados); Controle | Jornada (Gestão | Faltas); EPIs (Solicitações | EPIs); EPIs (Gestão | EPIs); EPIs (Ficha Técnica | Cargos | EPIs); Vale | Transporte (Gestão | Vale Transporte); Contratação (Contratação | Fase 1); Contratação (Contratação | Fase 2); Contratação (Contratação | Fase 3); Contratação (Contratação | Fase 4); Contratação (Contratação | Fase 5); Desligamento (Desligamento | Solicitação | Colaborador); Desligamento (Desligamento | Solicitação | Empresa); Desligamento (Desligamento | Acordo); Desligamento (Gestão | Desligamento); Compras (Solicitações | Compra); Gestão | Empréstimos (Solicitação | Empréstimos); Folha | Pagamento (Folha | Pagamento); Folha | Pagamento (Gestão | Vales); Folha | Pagamento (Gestão | Empréstimos); Solicit | Pag | Departamento Pessoal (Novo Pipeline); Histórico; Solução automatizada "Departamento Pessoal"


### Limpeza | Copa | Conservação (menu 60)

Nenhum papel configurado nesta seção (9 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Compras (Novo Pipeline); Limpeza (Segunda); Limpeza (Terça); Limpeza (Quarta); Limpeza (Quinta); Limpeza (Sexta); Limpeza (Sábado); Histórico; Solução automatizada "Limpeza | Copa | Conservação"


### Manuseio | Embalagem (menu 62)

Nenhum papel configurado nesta seção (16 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Gestão | Manuseio (Planejamento | Times); Gestão | Manuseio (Manu | 02); Gestão | Manuseio (Manu | 03); Gestão | Manuseio (Manu | 04); Gestão | Manuseio (Manu | 05); Gestão | Manuseio (Manu | 06); Gestão | Manuseio (Manu | 07); Gestão | Manuseio (Manu | 08); Gestão | Manuseio (Manu | 09); Gestão | Manuseio (Manu | 10); Gestão | Manuseio (Time | Manu 01); Conserto | Interno (Solicitações | Conserto); Box | Manuseio (Box | Entrada); Box | Manuseio (Box | Saída); Histórico; Solução automatizada "Manuseio | Embalagem"


### Contas a Receber (menu 70)

Nenhum papel configurado nesta seção (24 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Boleto Bancário (✅ Emissão Boleto); Boleto Bancário (⚡ Status | Pagamento | Boleto); Boleto Bancário (⚠ Fluxo de Cadência | Cobrança); Boleto Bancário (⏱ Histórico | Boletos); PIX e Transferências (⏱ Programação | Pix e Transferência); PIX e Transferências (Agendado | Janeiro | 2026); PIX e Transferências (Agendado | Fevereiro | 2026); Auditoria | Entradas (Auditoria | Boletos); Auditoria | Entradas (Auditoria | Pix e Transferências); NF | Simples Remessa (Nota Fiscal | Simples Remessa); NF | Simples Remessa (Histórico | NF | Emitidas); NF | Faturamento (Emissão | NF | Faturamento); NF | Faturamento (Tipos | Pagamento); NF | Faturamento (Histórico | NF | Emitidas); Contas a Receber (Realizar Programação); Contas a Receber (Boletos | Vencidos | Aberto); Contas a Receber (✅ Contas a Receber | Negócios); Contas a Receber (▶ Contas a Receber | Pedido | Item); Contas | Bancárias (Novo Pipeline); Análise | Cadastro (✅ Análise | Cadastro | Clientes); Análise | Cadastro (✅ Análise | Cadastro | Fornecedores); Análise | Cadastro (✅ Análise | Cadastro | Transportadoras); Histórico; Solução automatizada "Contas a Receber"


### Gestão | Produtividade (menu 72)

Nenhum papel configurado nesta seção (4 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Task Score | Pontuação (Novo Pipeline); Remuneração | Variável (Novo Pipeline); Histórico; Solução automatizada "Gestão | Produtividade"


### Inteligência | Dados (menu 74)

Papéis e quem tem:

- **Nome da função** (id 90): Theo Melo (usuário), Vanessa Nunes (usuário), Andriele Santos (usuário), Danyelle Paiva (usuário), Gabryelly Eduarda (usuário), Guilherme França (usuário)

**Empresas (Clientes) · Cadastro | Empresas | CNPJá (`DYNAMIC_1316_C278`)**

| Ação | Nome da função |
|---|---|
| Ler | todos |
| Adicionar | todos |
| Editar | todos |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | 1 |
| Regras de automação | sim |
| Valor nas etapas de kanban | sim |
| Mover para a etapa | — |

Exceções por etapa/campo: Nome da função: READ na etapa «Filtro | Seleção» = todos

**Empresas (Clientes) · Cadastro | Empresas | Raspagem | Instagram (`DYNAMIC_1316_C828`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Empresas (Clientes) · Cadastro | Empresas | Agente IA (`DYNAMIC_1316_C832`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Empresas (Clientes) · Cadastro | Empresas | Raspagem | LinkedIn (`DYNAMIC_1316_C862`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Empresas (Clientes) · Atualização | Empresa | Dados | CNPJá (`DYNAMIC_1316_C884`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | CNPJá (`DYNAMIC_1320_C280`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Raspagem | Instagram (`DYNAMIC_1320_C844`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Agente IA (`DYNAMIC_1320_C846`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Google Maps (`DYNAMIC_1320_C848`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Raspagem | Amigos | Facebook (`DYNAMIC_1320_C858`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Raspagem | Amigos | Facebook (`DYNAMIC_1320_C860`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Fornecedores · Cadastro | Fornecedores | Planilhas (`DYNAMIC_1320_C872`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Transportadoras · Cadastro | Transportadoras | CNPJá (`DYNAMIC_1324_C282`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Transportadoras · Cadastro | Transportadoras | Guias (`DYNAMIC_1324_C850`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Transportadoras · Cadastro | Transportadoras | Agente IA (`DYNAMIC_1324_C854`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Stakeholders (Empresas) · ☑ Stakeholders | LinkedIn (`DYNAMIC_1328_C284`)**

| Ação | Nome da função |
|---|---|
| Ler | próprios |
| Adicionar | próprios |
| Editar | próprios |
| Editar como observador | — |
| Excluir | próprios |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | 1 |
| Regras de automação | — |
| Valor nas etapas de kanban | sim |
| Mover para a etapa | ANY |

**Stakeholders (Empresas) · ✅ Stakeholders | Instagram (`DYNAMIC_1328_C856`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Stakeholders (Empresas) · ⚡ Agente IA | Stakeholders (`DYNAMIC_1328_C870`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Produtos · Novo Pipeline (`DYNAMIC_1466_C440`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Colaboradores | Concorrentes | Fornecedores · Cadastro | Colaboradores | Raspagem | LinkedIn (`DYNAMIC_1816_C864`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Concorrentes | Inteligência Dados · Cadastro | Concorrentes | Agente IA (`DYNAMIC_1820_C866`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Concorrentes | Inteligência Dados · Novo Pipeline (`DYNAMIC_1820_C868`)**

| Ação | Nome da função |
|---|---|
| Ler | — |
| Adicionar | — |
| Editar | — |
| Editar como observador | — |
| Excluir | — |
| Exportar | — |
| Importar | — |
| Permitir formulário de visualização personalizado | — |
| Regras de automação | — |
| Valor nas etapas de kanban | — |
| Mover para a etapa | — |

**Histórico (`AS_EVENT_74`)**

| Ação | Nome da função |
|---|---|
| Visualizar | 1 |

**Solução automatizada "Inteligência | Dados" (`AS_CONFIG_74`)**

| Ação | Nome da função |
|---|---|
| Gerenciar pipelines | — |
| Gerenciar etapas | — |
| Gerenciar campos | — |
| Excluir campos | — |
| Gerenciar layout do formulário do item do CRM | — |
| Gerenciar fluxos de trabalho | — |
| Gerenciar Automações Inteligentes de Processos | — |
| O usuário pode editar preferências | — |


### Automação - Agentes IA (menu 76)

Nenhum papel configurado nesta seção (2 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Histórico; Solução automatizada "Automação - Agentes IA"


### Estoque | Triagem (menu 80)

Nenhum papel configurado nesta seção (18 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Recebimento | Estoque (✔ Recebimento); Recebimento | Estoque (⚠ Trocas | Itens); Recebimento | Estoque (⚡ Triagem | Itens); Recebimento | Estoque (♻ Conserto | Interno); Recebimento | Estoque (❌ Devolução | Itens); Recebimento | Estoque (⏱ Histórico); Recebimento | Estoque (⛔ Pendências); Armazenagem | Estoque (✅ Armazenagem | Entrada); Armazenagem | Estoque (Porta Pallet | PP01); Armazenagem | Estoque (Porta Pallet | PP02); Armazenagem | Estoque (Porta Pallet | PP03); Armazenagem | Estoque (♻ Armazenagem | Saída); Armazenagem | Estoque (⏱ Histórico); Armazenagem | Estoque (⚡ Solicitação | Material); Armazenagem | Estoque (⛔ Pendências); Inventário | Estoque (Inventário); Histórico; Solução automatizada "Estoque | Triagem"


### Compras | 2.0 (menu 82)

Nenhum papel configurado nesta seção (23 entidades/blocos de direitos). Na prática só **administradores do portal** acessam/configuram (o Bitrix trata a seção sem papel como fechada).

Entidades da seção: Solicitação | Revenda (✅ Cot | Pronta Entrega | Liso); Solicitação | Revenda (⏱ Histórico | Produto); Solicitação | Revenda (Cot | Fabricado | Personalizado); Solicitação | Revenda (Cot | Fabricado | Liso); Solicitação | Revenda (Cot | Gravação); Solicitação | Revenda (Homologação | Fornecedor); Solicitação | Revenda (⛔ Pendências); Solicitação | Revenda (⏱ Histórico | Gravação); Ordem | Compra (✅ Compras | Pronta Entrega | Liso); Ordem | Compra (Compras | Fabricado | Personalizado); Ordem | Compra (Compras | Fabricado | Liso); Ordem | Compra (⏱ Histórico); Ordem | Compra (⛔ Pendências); Ordem | Compra (Pedidos Cancelados); Acompanhamento | Pedidos (✅ Pronta Entrega | Liso); Acompanhamento | Pedidos (Fabricado | Personalizado); Acompanhamento | Pedidos (Fabricado | Liso); Acompanhamento | Pedidos (Gravação | Externa); Acompanhamento | Pedidos (Gravação | Interna); Acompanhamento | Pedidos (⛔ Pendências); Acompanhamento | Pedidos (⏱ Histórico); Histórico; Solução automatizada "Compras | 2.0"


### Soluções automatizadas (menu AUTOMATED_SOLUTION_LIST)

Papéis e quem tem:

- **Administrador** (id 30): Administradores (grupo), Departamento - Tecnologia (usuário)
- **Gerente** (id 38): Tecnologia e Processos (departamento)
- **Prospecção** (id 54): (ninguém)

**Soluções automatizadas (`AUTOMATED_SOLUTION`)**

| Ação | Administrador | Gerente | Prospecção |
|---|---|---|---|
| Editar soluções automatizadas | 1 | — | — |
| Editar configurações | 1 | — | — |


## 3. Tarefas (Tarefas → Permissões de acesso)

- **Acesso total** — membros mostrados na tela: Abner Pereira (usuário), Joaquim - Diretor (usuário)
- **Supervisor** — membros mostrados na tela: (ninguém)
- **Colaborador** — membros mostrados na tela: Murilo (usuário)

| Bloco | Permissão | Acesso total | Supervisor | Colaborador |
|---|---|---|---|---|
| Tarefas | Responsável: editar tarefa | sim | não | não |
| Tarefas | Responsável: delegar tarefa | sim | sim | sim |
| Tarefas | Responsável: adicionar participantes | sim | não | não |
| Tarefas | Responsável: alterar responsável | sim | sim | sim |
| Tarefas | Responsável: editar lista de verificação | sim | não | não |
| Tarefas | Responsável: adicionar novos itens à lista de verificação | sim | sim | sim |
| Tarefas | Criador: editar tarefa concluída | sim | sim | sim |
| Tarefas | Criador: excluir tarefa | sim | sim | sim |
| Tarefas | Atribuir tarefa aos colaboradores do próprio departamento | sim | sim | sim |
| Tarefas | Atribuir tarefa ao chefe do próprio departamento | sim | sim | sim |
| Tarefas | Ver todas as tarefas no próprio departamento | sim | não | não |
| Tarefas | Editar tarefas disponíveis no próprio departamento | sim | não | não |
| Tarefas | Editar tarefas concluídas disponíveis no próprio departamento | sim | não | não |
| Tarefas | Excluir tarefas disponíveis no próprio departamento | sim | não | não |
| Tarefas | Atribuir tarefa aos chefes de outros departamentos | sim | sim | sim |
| Tarefas | Atribuir tarefa aos colaboradores de outros departamentos | sim | sim | sim |
| Tarefas | Ver todas as tarefas em outros departamentos | sim | não | não |
| Tarefas | Editar tarefas disponíveis em outros departamentos | sim | não | não |
| Tarefas | Editar tarefas concluídas disponíveis em outros departamentos | sim | não | não |
| Tarefas | Excluir tarefas disponíveis em outros departamentos | sim | sim | não |
| Tarefas | Exportar tarefas acessíveis | sim | sim | sim |
| Tarefas | Importar tarefas | sim | sim | sim |
| Modelos | Criar modelos de tarefa | sim | sim | sim |
| Modelos | Ver modelos do próprio departamento | sim | não | não |
| Modelos | Ver modelos de outros departamentos | sim | não | não |
| Modelos | Editar modelos do próprio departamento | sim | não | não |
| Modelos | Editar modelos de outros departamentos | sim | não | não |
| Modelos | Excluir modelos acessíveis | sim | não | não |
| Fluxos | Criar fluxos | sim | sim | sim |
| Regras de automação | Criar regras de automação para tarefas próprias | sim | sim | sim |
| Permissões de acesso | Gerenciar permissões de acesso | não | não | não |

Observação: a tela só lista como membros os usuários adicionados à mão; o Bitrix aplica o papel **Colaborador** a quem não está em outro papel e **Supervisor** aos chefes de departamento (regra padrão do produto — não exibida como membro).


## 4. Processos de usuário (Automação → Processos / `bizproc/processes`) e Listas

A página `/bizproc/userprocesses/` ("Meus processos") abre **vazia** para o dono: nenhum processo em andamento nem tarefa dele. O catálogo de processos está em `/bizproc/processes/` (8 processos) e as listas da empresa em `/company/lists/` (4 listas).


### Processo 15 · Relatório de Despesas

Descrição: Envie um relatório de despesas para aprovação através da estrutura da empresa.

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Título Nome Sim Não 20 Descrição Série Não Não 30 Montante Série Sim Não 40 Moeda Lista Não Não 50 Documentos e recibos Arquivo Não Não 60 Confirmado Lista Não Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): Relatório de Despesas 11/03/2019 18:09:42 Joaquim - Diretor Criar
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total; Usuário Joaquim - Diretor: → Acesso total; Todos os visitantes: → Adicionar

### Processo 17 · Pedido de Compra

Descrição: Crie um pedido de compra e envie-o para aprovação. Inclua informações e documentação sobre a compra.

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Titulo Nome Sim Não 20 Montante Série Não Não 30 Moeda Lista Não Não 40 Arquivo Arquivo Não Não 50 Confirmado Lista Não Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): Pedido de Compra 11/03/2019 18:09:43 Joaquim - Diretor Criar
- Itens visíveis ao dono (contador da grade): 2
- Acesso: Grupo Administradores: → Acesso total; Usuário Joaquim - Diretor: → Acesso total; Todos os visitantes: → Adicionar

### Processo 19 · Solicitações Gerais

Descrição: Envie qualquer tipo de solicitação ao empregado que você indicar.

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Título Nome Sim Não 20 Descrição Visualizar Texto Não Não 30 Nível de prioridade Lista Não Não 40 Enviar solicitação para Link para Colaborador Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): Solicitações Gerais 11/03/2019 18:09:43 Joaquim - Diretor Criar
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total; Usuário Joaquim - Diretor: → Acesso total; Todos os visitantes: → Adicionar

### Processo 21 · Viagem de Negócios

Descrição: Obtenha uma viagem de negócios aprovada e processada completamente com este fluxo de trabalho. O processo de aprovação aumenta a hierarquia da empresa e, em seguida, contabiliza a documentação. Você receberá notificações à medida que a aprovação avança.

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Título Nome Sim Não 20 Destino Série Não Não 30 Data de Início Data Sim Não 40 Data de término planejada Data Sim Não 50 Objetivo Visualizar Texto Não Não 60 Despesas Planejadas Série Não Não 70 Moeda Lista Não Não 80 Documentos relacionados Arquivo Não Sim 90 Documentos enviados Lista Não Não 100 Aprovado Lista Não Não 110 Documentos anexados Arquivo Não Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): Viagem de Negócios 11/03/2019 18:09:44 Joaquim - Diretor Criar
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total; Usuário Joaquim - Diretor: → Acesso total; Todos os visitantes: → Adicionar

### Processo 23 · Deixar Aprovação

Descrição: Solicite uma licença rapidamente sem papel necessário. As solicitações são primeiramente aprovadas pelo (s) chefe (s) de departamento e depois enviadas para processamento por um gerente de RH. Preencha os campos com as informações relevantes para a sua licença e notificação será enviada quando a licença é aprovada ou negada.

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Título Nome Sim Não 20 Data de Início Data Sim Não 30 Data Final Data Sim Não 40 Tipo de Ausência Lista Sim Não 50 Aprovado Lista Não Não 60 Motivo da Licença Visualizar Texto Não Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): Deixar Aprovação 11/03/2019 18:09:44 Joaquim - Diretor Criar
- Itens visíveis ao dono (contador da grade): 1
- Acesso: Grupo Administradores: → Acesso total; Usuário Joaquim - Diretor: → Acesso total; Todos os visitantes: → Adicionar

### Processo 62 · SOLICITAÇÃO DE CONTRATAÇÃO

Descrição: objetivo do Fluxo é automatizar a solicitação de Contratação de novos Colaboradores

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 1
- Acesso: Departamento Recursos Humanos (Gestão de Talentos): Todos os colaboradores do departamento: → Acesso total; Departamento Recursos Humanos (Gestão de Talentos): Todos os colaboradores do departamento e sub-departamentos: → Acesso total; Colaborador e supervisores Joaquim - Diretor: → Acesso total; Grupo Administradores: → Acesso total

### Processo 64 · Atualizar dados

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total

### Processo 66 · SERVIÇO - GRAVAÇÃO - SERIGRAFIA

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Departamento Serigrafia: Todos os colaboradores do departamento: → Ler; Grupo Administradores: → Acesso total

### Lista 30 · Canal Aberto Promo Brindes

Descrição: Contém respostas predefinidas para uso com Canais Abertos Canal Aberto Promo Brindes

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não 20 Texto da resposta predefinida Texto detalhado Sim Não 30 Classificação Ordenar Não Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 5
- Acesso: Grupo Administradores: → Acesso total; : → Edição limitada; : → Edição limitada; : → Edição limitada

### Lista 68 · 0

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total

### Lista 70 · ESTADOS

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 1
- Acesso: Grupo Administradores: → Acesso total

### Lista 78 · Controle de Vale Mensal

Descrição: Controle de Vale Mensal, enviar mensagem para os colaboradores

- Campos (ordem, nome, tipo, obrigatório, múltiplo): 10 Nome Nome Sim Não
- Modelos de fluxo (nome, modificado, por, executa automaticamente): nenhum modelo ("Não há templates")
- Itens visíveis ao dono (contador da grade): 0
- Acesso: Grupo Administradores: → Acesso total

Modelo de aprovação dos 5 processos de 2019 (15, 17, 19, 21, 23): o fluxo sequencial "ao criar" decodificado no estudo B2 (`bx2/B2/dec/19.md` … `27.md`): chefe do autor → Diretor; o usuário #2 processa o pagamento (despesas). Os processos 62, 64 e 66 **não têm modelo de fluxo** — são só formulários.


## 5. Configurações do CRM que a API não entrega (Outras configurações, telefonia, canal aberto)

### 5.1 CRM → Configurações → Outras configurações (`/crm/configs/config/`)

| Configuração | Valor na tela |
|---|---|
| Ordenar itens por nome do usuário | ENABLE_USER_NAME_SORTING=MARCADO |
| Ativar visualizador de arquivos | ENABLE_FILE_PREVIEWER_IN_KANBAN_AND_GRID=MARCADO |
| Permitir adicionar novos produtos fora do catálogo | ENABLE_CREATION_ENTITY_COMMODITY_ITEM=MARCADO |
| Rounding precision, decimal places | VALUE_PRECISION=['8'] |
| Tornar leads disponíveis para todos (padrão) | LEAD_OPENED=MARCADO |
| Exibição da lista padrão | LEAD_DEFAULT_LIST_VIEW=['Kanban de Lead'] |
| Exportar SKU detalhadas | EXPORT_LEAD_PRODUCT_ROWS=MARCADO |
| Ativar o modo de repetição de vendas | AUTO_GEN_RC=MARCADO |
| Ativar o modo de criação de clientes potenciais herdados | AUTO_USING_FINISHED_LEAD=desmarcado |
| Use CoPilot para preencher campos | COPILOT_FILL_FIELDS_LEAD=MARCADO |
| Tornar contatos disponíveis para todos (padrão) | CONTACT_OPENED=MARCADO |
| Exibição da lista padrão | CONTACT_DEFAULT_LIST_VIEW=['Lista'] |
| Use CoPilot para preencher campos | COPILOT_FILL_FIELDS_CONTACT=MARCADO |
| Tornar empresas disponíveis para todos (padrão) | COMPANY_OPENED=MARCADO |
| Exibição da lista padrão | COMPANY_DEFAULT_LIST_VIEW=['Lista'] |
| Use CoPilot para preencher campos | COPILOT_FILL_FIELDS_COMPANY=MARCADO |
| Tornar negócios disponíveis para todos (padrão) | DEAL_OPENED=MARCADO |
| Exibição da lista padrão | DEAL_DEFAULT_LIST_VIEW=['Kanban de negócio'] |
| Atualizar data de fechamento do negócio quando o negócio chegar à etapa final | REFRESH_DEAL_CLOSEDATE=MARCADO |
| Duração planejada do ciclo do negócio, dias | DEAL_DAYS_BEFORE_CLOSE='7' |
| Exportar SKU detalhadas | EXPORT_DEAL_PRODUCT_ROWS=MARCADO |
| Use CoPilot para preencher campos | COPILOT_FILL_FIELDS_DEAL=MARCADO |
| Exibição da lista padrão | INVOICE_DEFAULT_LIST_VIEW=['Lista'] |
| Duração planejada do ciclo da fatura, dias | SMART_INVOICE_DAYS_BEFORE_CLOSE='7' |
| Tornar orçamentos disponíveis para todos (padrão) | QUOTE_OPENED=MARCADO |
| Duração planejada do ciclo do orçamento, dias | QUOTE_DAYS_BEFORE_CLOSE='7' |
| Criar automaticamente contatos, empresas, Negócios, faturas e orçamentos | CONVERSION_ENABLE_AUTOCREATION=MARCADO |
| Notificar clientes por | NOTIFICATIONS_SENDER=['Seleção automática'] |
| Verificar campos personalizados obrigatórios | ENABLE_REST_REQ_USER_FIELD_CHECK=desmarcado |
| Criar eventos no calendário para todas as chamadas | ENABLE_CREATE_CALENDAR_EVENT_FOR_CALL=desmarcado |
| Salvar as chamadas finalizadas no calendário | CALENDAR_DISPLAY_COMPLETED_CALLS=MARCADO |
| Mostrar reuniões realizadas no calendário | CALENDAR_DISPLAY_COMPLETED_MEETINGS=MARCADO |
| Salvar chamadas transferidas no calendário | CALENDAR_KEEP_REASSIGNED_CALLS=MARCADO |
| Salvar reuniões transferidas no calendário | CALENDAR_KEEP_REASSIGNED_MEETINGS=MARCADO |
| Manter tarefas ao excluir entidades de CRM | KEEP_UNBOUND_TASKS=MARCADO |
| Modo contador | ACTIVITY_RESPONSIBLE_COUNTERS=['Pessoa responsável pelo item'] |
| Keep tasks open at final stage | KEEP_TASKS_ON_FINAL_STAGE=desmarcado |
| Exibição da lista padrão | ACTIVITY_DEFAULT_LIST_VIEW=['Lista padrão de atividade'] |
| Ocultar status da atividade nos blocos de kanban e itens da lista | REMOVE_ENTITY_BADGES_INTERVAL_DAYS=['30 dias'] |
| Marcar mensagens como correspondência de cliente se enviadas de e-mails de colaboradores | MARK_FORWARDED_EMAIL_AS_OUTGOING=desmarcado |
| Permitir o envio de e-mails para qualquer endereço | ENABLE_UNCONNECTED_RECIPIENTS=MARCADO |
| Criar uma entidade ao enviar para um endereço que não pertence ao CRM | OUTGOING_EMAIL_OWNER_TYPE=['Contato'] |
| Código de serviço | SERVICE_CODE_ALLOCATION=['Adicionar ao corpo da mensagem'] |
| Adicionar "Enviado por Bitrix24" à assinatura | ENABLE_B24_EMAIL_SIGNATURE=desmarcado |
| Registrar evento de exportação | ENABLE_EXPORT_EVENT=MARCADO |
| Registrar evento de exibição | ENABLE_VIEW_EVENT=MARCADO |
| Intervalo de tempo para eventos de agrupamento | VIEW_EVENT_GROUPING_INTERVAL='60' |
| Registar eventos de exclusão de lead | ENABLE_LEAD_DELETION_EVENT=MARCADO |
| Registrar eventos de exclusão de contato | ENABLE_CONTACT_DELETION_EVENT=MARCADO |
| Registrar eventos de exclusão de empresa | ENABLE_COMPANY_DELETION_EVENT=MARCADO |
| Registrar eventos de exclusão de negócio | ENABLE_DEAL_DELETION_EVENT=MARCADO |
| Registrar eventos de exclusão de orçamento | ENABLE_QUOTE_DELETION_EVENT=MARCADO |
| Mostrar status e menus suspensos obsoletos | ENABLE_DEPRECATED_STATUSES=MARCADO |
| Formato do nome do cliente (para leads e contatos) | PERSON_NAME_FORMAT_ID=['José Carlos da Silva'] |
| Formato do link "callto:" | CALLTO_FORMAT=['formato personalizado'] |
| Template da URL | CALLTO_URL_TEMPLATE='callto:[phone]' |
| Evento "Onclick" |  |
| Converter números para formato internacional | CALLTO_NORMALIZE_NUMBER=MARCADO |
| Usar formato simples para mostrar a data de criação e modificação | ENABLE_SIMPLE_TIME_FORMAT=MARCADO |
| Ativar o controle de duplicados para Leads | ENABLE_LEAD_DUP_CONTROL=MARCADO |
| Ativar o controle de duplicados para contatos | ENABLE_CONTACT_DUP_CONTROL=MARCADO |
| Ativar o controle de duplicados para empresas | ENABLE_COMPANY_DUP_CONTROL=MARCADO |
| Excluir leads para a Lixeira | ENABLE_LEAD_RECYCLE_BIN=MARCADO |
| Excluir contatos para a Lixeira | ENABLE_CONTACT_RECYCLE_BIN=MARCADO |
| Excluir empresas para a Lixeira | ENABLE_COMPANY_RECYCLE_BIN=MARCADO |
| Excluir negócios para a Lixeira | ENABLE_DEAL_RECYCLE_BIN=MARCADO |

### 5.2 Telefonia → criação automática de lead e distribuição (`/telephony/edit.php?ID=…`)

| Linha (ID) | Cria no CRM | Para quais chamadas | Origem gravada | Fila (distribuição) | Encaminha ao responsável do CRM | Gravação | Horário de trabalho ligado |
|---|---|---|---|---|---|---|---|
| Promo Brindes Principal (4) | automaticamente cria um novo Lead | Todas as chamadas | Marketing | Whatsapp | Principal | SIM | SIM | não |
| Whatsapp - Ligações (16) | automaticamente cria um novo Lead | Todas as chamadas | Marketing | Whatsapp | Principal | não | SIM | não |
| Comercial Henrique- (18) | automaticamente cria um novo Lead | Todas as chamadas | Marketing | Whatsapp | Henrique | não | SIM | não |
| Logistica Tiago (22) | automaticamente cria um novo Lead | Todas as chamadas | Marketing | Whatsapp | Logistica Andressa | SIM | SIM | não |
| Logistica Marcus (24) | automaticamente cria um novo Lead | Todas as chamadas | Marketing | Whatsapp | Logistica Marcus | SIM | SIM | não |

**Leitura:** as 5 linhas criam lead **para todas as chamadas** (entrada **e saída**) de número desconhecido, com a origem "Marketing | Whatsapp". Isso explica os leads criados por financeiro e logística (B3) — é configuração da linha, não robô.

### 5.3 Canal Aberto (Whatcrm, linha 44)

Já lido pela API (B3, `raw_imopenlines_config_list_get.json`): CRM ligado, **cria lead** na 1ª mensagem (`CRM_CREATE=lead`), origem `34|BITRIX_WHATCRM…` ("WHATSAPP"), fila "all" com 60 s por atendente. A tela não mostra nada além disso.

### 5.4 Controle de duplicados e exceções

Controle de duplicados **ligado** para Lead, Contato e Empresa (5.1). Exceções (`/crm/configs/exclusion/`): ver o arquivo cru `bx-ui/cfg/` — a lista de exceções é de números/e-mails, não copiada aqui (dado de contato).

### 5.5 Processos de negócio de Empresa e Contato (CRM → Configurações → Processos de negócio)

- **Empresa** (6 modelos; coluna final = executa automaticamente ao Criar/Atualizar/Não): Atribuir Contatos ao Responsável (Claude) 04/11/2026 17:17:58 Joaquim - Diretor Não Buscar Dados Cadastrais - Cliente (Claude) 04/11/2026 18:16:39 Joaquim - Diretor Não Atualiza CNPJ (Claude) 04/11/2026 18:16:53 Joaquim - Diretor Não Buscar Dados Cadastrais - Fornecedor/Transportadora (Claude) 04/11/2026 18:17:07 Joaquim - Diretor Não Buscar Última Atualização (Claude) 04/11/2026 18:17:11 Joaquim - Diretor Não Atualização Histórico Carteira Comercial (Claude) 04/11/2026 18:17:14 Joaquim - Diretor Não
- **Contato** (5 modelos; coluna final = executa automaticamente ao Criar/Atualizar/Não): Mensagem Whats Contato Fornecedor (Claude) 04/11/2026 18:11:59 Joaquim - Diretor Não Enviar Email (Claude) 04/11/2026 18:12:03 Joaquim - Diretor Não Mensagem de WhatsApp (Claude) 04/11/2026 18:12:17 Joaquim - Diretor Não WhatsApp Novo - N8N - EvoAPI (Claude) 04/11/2026 18:12:21 Joaquim - Diretor Não Atribuir Contatos ao Responsável (Claude) 04/11/2026 18:12:35 Joaquim - Diretor Criar
- **Lead** (1 modelos; coluna final = executa automaticamente ao Criar/Atualizar/Não): Processar Lead 19/08/2025 17:45:21 Joaquim - Diretor Criar
- **Negócio** (9 modelos; coluna final = executa automaticamente ao Criar/Atualizar/Não): Adicionar Produtos (Claude) 04/11/2026 17:06:59 Joaquim - Diretor Não Nome do Card (Claude) 04/11/2026 17:07:00 Joaquim - Diretor Criar Atualizar Adiciona Dados da Empresa (Claude) 04/11/2026 17:07:01 Joaquim - Diretor Criar Atualizar Grupo de Produtos (Claude) 04/11/2026 17:07:05 Joaquim - Diretor Atualizar Crédito Aprovado (Claude) 04/11/2026 17:07:34 Joaquim - Diretor Não Crédito Reprovado (Claude) 04/11/2026 17:07:35 Joaquim - Diretor Não Numeracao Negocio - Gera (Claude) 05/11/2026 07:46:30 Joaquim - Diretor Criar Atualizar Recebe Numero Orcamento (Claude) 05/11/2026 08:42:01 Joaquim - Diretor Não Busca Numero Orcamento (Claude) 05/11/2026 09:16:21 Joaquim - Diretor Criar Atualizar
- **Orçamento** (13 modelos; coluna final = executa automaticamente ao Criar/Atualizar/Não): Vincula Contato a Empresa (Claude) 04/11/2026 18:18:07 Joaquim - Diretor Criar Arte Atualiza Orçamento (Claude) 04/11/2026 18:18:15 Joaquim - Diretor Não Orçamento | Mockup por item (Claude) 04/11/2026 23:25:35 Joaquim - Diretor Criar Atualizar Alterar Status Orçamento (Claude) 05/11/2026 06:42:45 Joaquim - Diretor Não Repassa Numero pro Negocio (Claude) 05/11/2026 08:42:07 Joaquim - Diretor Não Nome do Card - Cria (Claude) 05/11/2026 10:28:03 Joaquim - Diretor Criar Nome do Card - Atualiza (Claude) 05/11/2026 10:28:05 Joaquim - Diretor Atualizar ZZ Sonda V1 (Claude) 05/11/2026 20:59:28 Joaquim - Diretor Não ZZ Sonda Cond B (Claude) 05/11/2026 21:00:38 Joaquim - Diretor Não ZZ Sonda Data (Claude) 05/11/2026 21:03:27 Joaquim - Diretor Não ZZ Sonda G (Claude) 05/11/2026 21:05:51 Joaquim - Diretor Não Orçamento | Fila | Prazo e Cobrança (Claude) 05/11/2026 21:07:19 Joaquim - Diretor Não ZZ Sonda I (Claude) 05/11/2026 21:08:31 Joaquim - Diretor Não

## 6. O que não foi lido nesta passada

- **Drive**: permissões por pasta só aparecem no menu "Compartilhar/Permissões" de cada pasta (pop-up por pasta) — não lidas. NÃO CONFERÍVEL nesta passada.
- **Grupos de trabalho**: membros e cargos já lidos pela API no B3 (`bx2/B3/sonet_group_membros_cargos.json`); as permissões internas de cada grupo (quem cria tarefa, quem modera) não foram abertas.
- **Administradores do portal**: a tela de permissões do CRM mostra o grupo "Administradores" (G1) dentro do papel Administrador, mas não lista quem está no grupo. NÃO CONFERÍVEL nesta passada.
- **Fatura antiga (INVOICE)**: a tela de automação da fatura antiga não abre (falha de rede/redirecionamento); a fatura em uso é a nova (31).
