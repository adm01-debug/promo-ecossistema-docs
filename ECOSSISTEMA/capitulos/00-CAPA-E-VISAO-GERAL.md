# MANUAL DO ECOSSISTEMA PROMO BRINDES

> **Nesta cópia separada, os links do sumário levam ao manual único.** Use `../MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` para navegar pelas Partes.


**O papel de cada sistema, quem é dono de cada dado e a linha do tempo de cada pedido, departamento e colaborador — do primeiro contato com o cliente à entrega, cobrança e pós-venda.**

- **Versão:** 1.8 — 08/12/2026. **O que mudou desde a 1.7:** (1) **DD-131 a DD-139 decididas** por delegação do dono ("decida e execute por mim! eu autorizo!"), com as recomendações da 10.2.14 adotadas e o texto final na 10.1 (preço promocional com proposta de 7 dias, CNPJ na proposta, desconto por tiragem, alçada da solicitação de compra, tolerâncias da conferência, pesos da nota do fornecedor, gravadora eventual; Convenia só depois de confirmar a conta; reserva de sala não se constrói agora). (2) **FA-58 corrigida no código** (Lalamove #860 na main; publicação pendente na Vercel). (3) **Finance aplicado no banco** em 08/12 21:51 UTC (EX-21: 10 migrations, trava de PIX e recebimento de pagamento entre sistemas). (4) Andamento EX-24 a EX-26: migrations do DP paradas desde 26/11 por arquivo inexistente na lista fechada do workflow, sondagens de segurança do DP sem conexão e Vercel do Lalamove no plano Hobby.
- **Versão anterior:** 1.7 — 08/12/2026. **O que mudou desde a 1.6:** cobertura C10, as imagens e os vídeos de processo restantes do servidor: 752 imagens únicas das pastas de ideias, requisitos, processos e Bitrix lidas uma a uma (C10-1 a C10-6) e as 6 gravações da Promo sobre processo (3 Looms do Bitrix transcritos localmente, 2 vídeos do modelo de OS do Fast e 1 do fluxo de Compras, C10-V): 18 achados com a marca "(C10, v1.7)"; **contradição corrigida:** no Lalamove a troca de motorista só vale depois de 15 min do aceite e antes da coleta, e a taxa de urgência só enquanto procura motorista — o código libera além disso (FA-58); anexo de cobertura com o §9.7. Versão 1.6 preservada em `versoes/MANUAL-v1.6.md`.
- **Versão anterior:** 1.6 — 08/12/2026. **O que mudou desde a 1.5:** cobertura C9, os documentos dentro dos zips — dos backups dos agentes (436 zips; 180 documentos que não estavam no Acervo-IA) e do servidor (4.428 zips; 34 abertos, 65 documentos novos): 42 achados (C9-A-01..26, C9-B-01..16) aplicados nos capítulos, anexos e dossiês com a marca "(C9, v1.6)"; **contradições corrigidas:** o robô Lalamove → Expedição do Bitrix é o da etapa «Pedido Coletado» (a etapa `UC_5XQMX0` não existe), a data do [SRV-065] é 29/11/2025, o n8n não ganha fluxo de erro (DD-90), o IPI do Só Marcas não é 0% e pelo menos 89% das corridas Lalamove foram pedidas direto no portal; pendências novas do dono DD-131 a DD-139 (10.2.14); anexo de cobertura com o §9.6; andamento da execução com EX-21..23. Versão 1.5 preservada em `versoes/MANUAL-v1.5.md`.
- **Versão anterior:** 1.4 — 07/12/2026. **O que mudou desde a 1.3:** andamento da execução do plano conferido com `gh` em 07/12/2026 05:15 UTC — mescladas Zapp #3717 (RB-007), Champions #1081 (RB-042) e Loggi #708 (RB-092, migration ainda não aplicada); 11 PRs com migration esperando o dono; ordem obrigatória de aplicação, segredos novos, 17 descobertas (EX-01..17) e 5 decisões novas (DX-01..05) no anexo [Andamento da execução](../anexos/ANDAMENTO-EXECUCAO.md); tabela §0.1 do plano de replicação atualizada. Versão 1.3 preservada em `versoes/MANUAL-v1.3.md`.
- **Versão anterior:** 1.3 — 06/12/2026. **Ordem do dono para esta versão:** "exaustivo e minucioso, preparado para leitura de outros agentes de IA — nada que você descobriu ou aprendeu pode ficar fora dele". **O que mudou desde a 1.2:**
  1. **Decisões novas do dono (Parte 10.1):** DD-88 (tarefas, kanban, calendário e robôs por etapa em todos os sistemas; cada time vê no próprio sistema e no Zapp; Financeiro em três quadros; manuseio como time próprio no Fast), DD-89 (DP V3 é a fonte única de feriados), DD-90 (**não consertar o legado — replicar melhorado**), DD-91 (cartões das SPAs do Bitrix são de teste; nenhum dado de SPA migra), DD-92 (SPA antiga e 2.0 somam), DD-93 e DD-94 (regras do Zapp e decisões comerciais de out–nov/2026 que faltavam), DD-118 (vale limitado a 30%, aplicado), DD-120 (chave PIX do fornecedor: dono Singu; o Finance guarda cópia de leitura e só paga na chave validada). Decididas pelo dono durante a revisão final de 06/12: DD-48 (2º 50% do fabricado só depois da triagem aprovada), DD-101 (registros de voz do Zapp guardados para sempre) e DD-102 (vale: o colaborador pede no dia 14 e recebe no dia 15). Aprovadas as **DEC-01 a DEC-05** do plano de replicação: repositório `promo-tarefas`, feriados no DP, Bling com as 3 contas, modo fiscal sempre escolhido pelo vendedor (resolve DD-27) e cópia da O.S. fechada guardada no Promo Design (DEC-05; o **destino** da O.S. — interna → Fast, externa e fabricado → Supply — segue pendente na DD-11).
  2. **Pendências novas (Parte 10.2.6 a 10.2.10):** as 14 DEC que ainda travam cartões, 6 de gestão de acessos, prazos de robô, telefonia, coleta por sessão de usuário e 13 decisões vindas das falhas da arquitetura (FA) (vale e voz do Zapp já decididos: DD-102 e DD-101). **Revisão final (10.2.11 e 10.3):** ações do dono para as PRs andarem (DD-121 papéis da alçada, DD-122 lotes de migration, DD-123 segredo e mapa de vendedores da Gifts #4529) e dois conflitos novos (DD-124 envio da proposta por e-mail; DD-125 teto do rodízio). DD-55 traz as regras reais das premiações praticadas no n8n.
  3. **Execução já começou (06/12/2026, conferida com `gh` às 23:31 UTC):** mescladas — Zapp #3714 (limpeza de 730 dias desligada e aplicada), `promo-tarefas` #1 a #4 (RB-001, RB-003, RB-004 e parte do RB-007), DP #1042 (vale 30%) e Singu #557 (rodízio). Fechada: Gifts #4523 (substituída pela #4529; conteúdo guardado em tags `arquivo/2026-12-06/…`). Abertas: Gifts #4529, Finance #772, #776 e #777, DP #1038, #1045 e #1051, Supply #865, Champions #1079, Singu #561, #562 e #569. As Zapp #3709 e #3713 **não podem ser mescladas com a migration 058**, que religaria rotinas de apagar histórico de campanha e comandos de voz (DD-45, DD-101). Lista e links: `LEIA-PRIMEIRO-AGENTES-IA.md` §5.
  4. **Sete anexos novos:** tarefas/kanban/calendário, automação por etapa, plano de replicação do Bitrix (228 cartões RB), gestão de acessos, falhas e lacunas da arquitetura (FA-01 a FA-57), Bitrix24 automações e kanbans, e o **guia para agentes de IA** com o **índice de máquina** (JSON).
  5. **Leituras novas somadas à cobertura:** 305 fluxos do n8n nó a nó (N1–N5), o Bitrix pela API (B1–B3) e pelas telas (457 funis, permissões), e as conversas com IA (K1–K6). Os relatórios-fonte passam a ser publicados na pasta `fontes/`.
- **O que mudou da 1.1 para a 1.2:**
  1. Sete decisões novas do dono, de 06/12/2026, registradas como DD-41 a DD-47 (Parte 10.1): carteira (ativo / ex-cliente / prospect, 20 empresas protegidas), avisos automáticos do Finance pelo Zapp, pagamento a fornecedor, +2% também na gravação externa, guarda para sempre de toda interação no Singu, Lux alimentando o Singu e contexto do Champions e do Singu no Zapp.
  2. Pagamento a fornecedor: o Finance paga e avisa "pago"; o **Compras (Supply) envia o comprovante ao fornecedor, uma vez só, pelo Zapp**; alçada de R$ 5.000; troca de chave PIX só com 24 h de espera e videochamada gravada.
  3. A limpeza de mensagens de 730 dias do Zapp foi desligada; a primeira peça passa a ser feita e registrada em toda O.S.
  4. Seis leituras novas de cobertura do servidor e do Acervo-IA (COB-C1 a COB-C6) acrescentaram regras, lacunas e divergências históricas a vários capítulos.
  5. A Parte 10.2 tem as pendências novas DD-48 a DD-87 (a DD-48 foi decidida depois, em 06/12/2026, e está na 10.1), agrupadas por tema, cada uma com recomendação; a 10.3 separa o que já foi resolvido e as divergências históricas.
  6. Dois anexos novos (contexto do Zapp e regras de pagamento a fornecedor); o anexo de cobertura lista o que ainda ficou de fora e os segredos achados que precisam ser trocados.
  Registro completo: [`anexos/REGISTRO-DE-MUDANCAS-1.2.md`](../anexos/REGISTRO-DE-MUDANCAS-1.2.md); da 1.3: [`anexos/REGISTRO-DE-MUDANCAS-1.3.md`](../anexos/REGISTRO-DE-MUDANCAS-1.3.md).
- **Para agentes de IA:** comece por [`LEIA-PRIMEIRO-AGENTES-IA.md`](../LEIA-PRIMEIRO-AGENTES-IA.md) e use [`indice-maquina.json`](../indice-maquina.json) para achar sistemas, decisões, cartões, falhas, eventos e arquivos.
- **O que mudou da 1.0 para a 1.1:** ver [`anexos/REGISTRO-DE-MUDANCAS-1.1.md`](../anexos/REGISTRO-DE-MUDANCAS-1.1.md).
- **Escrito por:** Claude (Claude Code), a pedido de Joaquim (diretor).
- **Versão oficial versionada:** repositório **privado** [`adm01-debug/promo-ecossistema-docs`](https://github.com/adm01-debug/promo-ecossistema-docs) (aprovado pelo dono em 06/12/2026), com a fonte editável em `_fonte/capitulos/` e os scripts que montam o manual em `_fonte/scripts/`. **Espelho local:** `~/projetos/_docs/ECOSSISTEMA/` (no Windows: `\\wsl.localhost\Ubuntu-24.04\home\joaquim_ataides\projetos\_docs\ECOSSISTEMA\`); cópia de consulta no servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` (recomendação: pasta só de Diretoria e TI; quem acessa hoje: NÃO VERIFICADO).
- **Base de evidências:** 35 dossiês — 32 fichas técnicas de sistemas em `sistemas/` e 3 anexos (Bitrix24, organograma e auditoria de dados) em `anexos/` —, montados lendo o código da `main` de cada repositório em `~/projetos`, o Acervo-IA (planejamentos de todos os agentes de IA, inclusive as decisões e regras que o dono respondeu em 25–26/11/2026), o servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` e a especificação dos kanbans no Bitrix24. A leitura não alterou banco nem repositório; as PRs de execução que começaram em 06/12 estão listadas em `LEIA-PRIMEIRO-AGENTES-IA.md` §5. De onde veio cada informação: [`anexos/COBERTURA-DAS-FONTES.md`](../anexos/COBERTURA-DAS-FONTES.md).

---

## Sumário

1. [Como ler, legenda e códigos](#como-ler-este-manual)
2. [Parte 1 — O ecossistema em uma página](#parte-1--o-ecossistema-em-uma-página) · [jornada completa em texto](#121-a-jornada-completa-do-pedido-em-texto)
3. [Parte 2 — Fontes da verdade (quem é dono de cada dado)](#parte-2--fontes-da-verdade-de-onde-vem-cada-informação-sem-duplicar)
4. [Parte 3 — Jornada do pedido (46 passos: P01 a P45, mais o P32b)](#parte-3--a-jornada-do-pedido-linha-do-tempo-mestre)
5. [Parte 4 — Linha do tempo por departamento](#parte-4--linha-do-tempo-por-departamento)
6. [Parte 5 — Linha do tempo por cargo e colaborador](#parte-5--linha-do-tempo-por-colaborador-cargo)
7. [Parte 6 — Catálogo de sistemas (ficha de cada um)](#parte-6--catálogo-de-sistemas)
8. [Parte 7 — Matriz de integrações (conexões entre sistemas)](#parte-7--matriz-de-integrações)
9. [Parte 8 — Bitrix24: o que o dono desenhou e quem herda cada peça](#parte-8--bitrix24-o-que-o-dono-desenhou-e-quem-herda-cada-peça)
10. [Parte 8-B — As automações do n8n: inventário dos 305 fluxos e quem herda cada um](#parte-8-b--as-automações-do-n8n-inventário-completo-dos-305-fluxos-e-quem-herda-cada-um)
11. [Parte 9 — Estado real, o que falta conectar e o plano em ondas](#parte-9--estado-real-hoje-o-que-falta-conectar-e-o-plano-em-ondas)
12. [Parte 10 — Decisões que só o dono pode tomar](#parte-10--decisões-que-só-o-dono-pode-tomar)
13. [Glossário](#glossário) — palavras técnicas explicadas
14. **Anexos:**
    - [Cobertura das fontes](../anexos/COBERTURA-DAS-FONTES.md) — o que foi lido para escrever o manual
    - [Registro de mudanças da versão 1.1](../anexos/REGISTRO-DE-MUDANCAS-1.1.md)
    - [Zapp: contexto do Champions e do Singu na conversa](../anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md) — o que o Zapp mostra de cada cliente e as decisões Z-D1 a Z-D10 (DD-47)
    - [Regras de pagamento a fornecedor](../anexos/REGRAS-PAGAMENTO-FORNECEDOR.md) — quem pede, quem autoriza, quem paga, chave PIX e comprovante (DD-43)
    - [Auditoria de duplicação de dados](../anexos/AUDITORIA-DUPLICACAO-DADOS.md) — tabela por tabela, com evidência
    - [Bitrix24: linha do tempo](../anexos/BITRIX24-LINHA-DO-TEMPO.md) — como o processo foi desenhado no Bitrix
    - [Organograma](../anexos/ORGANOGRAMA.md)
    - [Ficha técnica produto × técnica e integração Design → Fast](../anexos/FICHA-TECNICA-DESIGN-FAST.md) — como cada produto é gravado em cada técnica
    - [Fichas por técnica de gravação](../anexos/FICHAS-POR-TECNICA.md) — todas as técnicas de personalização, campo a campo
    - [Registro de mudanças da versão 1.2](../anexos/REGISTRO-DE-MUDANCAS-1.2.md) · [da versão 1.3](../anexos/REGISTRO-DE-MUDANCAS-1.3.md)
    - **Novo na 1.7:** [Cobertura C10 (§9.7 do anexo de cobertura)](../anexos/COBERTURA-DAS-FONTES.md) · [Registro de mudanças da versão 1.7](../anexos/REGISTRO-DE-MUDANCAS-1.7.md)
    - **Novo na 1.8:** [DD-131 a DD-139 decididas (10.1)](#101-já-decididas-registradas) · [Andamento EX-24 a EX-26](../anexos/ANDAMENTO-EXECUCAO.md) · [Registro de mudanças da versão 1.8](../anexos/REGISTRO-DE-MUDANCAS-1.8.md)
    - **Novo na 1.4:** [Andamento da execução](../anexos/ANDAMENTO-EXECUCAO.md) — o que já está em produção, o que espera o dono, ordem de aplicação, segredos, descobertas e decisões novas · [Registro de mudanças da versão 1.4](../anexos/REGISTRO-DE-MUDANCAS-1.4.md)
    - **Novos na 1.3:**
    - [Tarefas, kanban e calendário em todos os sistemas](../anexos/TAREFAS-KANBAN-CALENDARIO.md) — o componente único `promo-tarefas`, quem vê o quê, 31 regras gatilho → tarefa (DD-88)
    - [Automação por etapa](../anexos/AUTOMACAO-POR-ETAPA.md) — o motor de robôs, as travas que nunca são puladas e o catálogo de 122 robôs em 21 quadros
    - [Plano de replicação do Bitrix24](../anexos/PLANO-REPLICACAO-BITRIX.md) — 228 cartões RB-001 a RB-228 em 9 ondas, corte por área e as decisões DEC-01 a DEC-19
    - [Gestão de acessos](../anexos/GESTAO-DE-ACESSOS.md) — como o Bitrix decide quem vê o quê e o desenho para os 14 sistemas
    - [Falhas e lacunas da arquitetura](../anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md) — FA-01 a FA-58, achadas nas conversas com IA, e as ações que só o dono pode fazer
    - [Bitrix24: automações e kanbans](../anexos/BITRIX24-AUTOMACOES-E-KANBANS.md) — inventário completo (SPAs, funis, campos, BizProc, robôs, tarefas, telefonia) e o mapa de herança
15. **Fichas técnicas dos sistemas:** pasta [`sistemas/`](../sistemas/) (um arquivo por sistema)
16. **Guia para agentes de IA:** [`LEIA-PRIMEIRO-AGENTES-IA.md`](../LEIA-PRIMEIRO-AGENTES-IA.md) e o índice de máquina [`indice-maquina.json`](../indice-maquina.json)
17. **Relatórios-fonte publicados:** pasta [`fontes/`](../fontes/) — cada achado do manual que cita um relatório (V1–V6, COB-C1 a C6, BX-B1 a B3, telas do Bitrix, N8N-N1 a N5, ANALISE-K1 a K6, MUDANCAS-E1 a E17 e os `MUDANCAS-Fn` da revisão final) aponta para o arquivo de mesmo nome nesta pasta. Convenção: `fontes/` espelha a pasta de trabalho `fontes/` (mesmo nome e mesma subpasta). Lista:
    - **Validações da v1.1:** `V1-COMERCIAL.md` (+ `V1-COMERCIAL-frag-A` a `frag-D`), `V2-OPERACAO.md`, `V3-CONSISTENCIA.md`, `V4-DADOS.md`, `V5-ACERVO.md`, `V6-SERVIDOR-BITRIX.md`
    - **Coberturas da v1.2:** `COB-C1.md` a `COB-C5.md`, `COB-C6.md` (+ `COB-C6-parteA` a `parteD`). As partes da C5 (`c5-partes`, H0 a H10) **não são publicadas**: ficam só na pasta de trabalho
    - **Bitrix pela API:** `BX-B1.md` (+ `BX-B1-anexo-campos.md`, 2.366 campos), `BX-B2.md`, `BX-B3.md`. Os mapas de herança por área do B1 (`heranca-H-A` a `H-E`) **não são publicados**: ficam só na pasta de trabalho
    - **Bitrix pelas telas:** `bx2/VALIDACAO-TELAS.md`, `bx2/ACESSOS-TELAS.md`, `bx2/ROBOS/ROBOS-RESUMO.md` e `bx2/ROBOS/ROBOS-<entidade>.md` (128 arquivos, um por entidade); roteiro `ROTEIRO-BITRIX-ROBOS.md` e `ROTEIRO-BITRIX-ROBOS-lista.md`
    - **n8n (305 fluxos, nó a nó):** `n8n/N8N-N1.md` a `n8n/N8N-N5.md`
    - **Conversas com IA:** `conversas/ANALISE-K1.md` a `ANALISE-K6.md`
    - **Regras e registros:** `REGRAS-PAGAMENTO-FORNECEDOR.md` (também em anexos), `MUDANCAS-E1.md` a `MUDANCAS-E17.md`, os `MUDANCAS-Fn.md` da revisão final, `BARRADOS.txt` (relatórios que a varredura de segredo barrou; vazio = nenhum) e os briefs `BRIEF-*.md` (regras de edição de cada versão)
    - Não são publicados: respostas cruas da API (`bx2/B1`, `B2`, `B3`, JSON), a lista de 3,9 MB `COB-C6-parteB-itens.tsv`, scripts e listas de segredos (só caminhos, nunca valores, ficam nos relatórios)

---

## Como ler este manual

| Se você quer… | Vá para |
|---|---|
| Entender o ecossistema em 5 minutos | Parte 1 (esta) |
| Saber de qual banco vem cada informação (sem duplicar) | Parte 2 — Fontes da verdade |
| Ver o caminho completo de um pedido, passo a passo, com quem faz e em qual sistema | Parte 3 — Jornada do pedido (a figura resumida está em 1.2.1) |
| Ver o dia a dia e o kanban de cada departamento | Parte 4 — Linha do tempo por departamento |
| Ver o que cada cargo/colaborador faz e em qual sistema | Parte 5 — Linha do tempo por colaborador |
| Ver a ficha de cada sistema (papel, telas, entradas e saídas) | Parte 6 — Catálogo de sistemas |
| Ver todas as conexões entre sistemas (existentes e a criar) | Parte 7 — Matriz de integrações |
| Saber como sair do Bitrix24 sem perder nada | Parte 8 — Bitrix24: o que o dono desenhou e quem herda cada peça |
| Ver as automações do n8n que ainda sustentam o processo | Parte 8-B — Automações do n8n |
| Saber o que falta para tudo ficar conectado, em ordem | Parte 9 — Estado real, lacunas e plano de conexão |
| Decisões que só o dono pode tomar | Parte 10 |
| Entender uma palavra técnica | Glossário (depois da Parte 10) |
| Saber de onde veio cada informação ou o que mudou em cada versão | Anexos (Cobertura das fontes; Registros de mudanças) e a pasta `fontes/` |
| Continuar o trabalho como agente de IA | `LEIA-PRIMEIRO-AGENTES-IA.md` e `indice-maquina.json` |
| Ver o plano de construção que substitui o Bitrix, cartão a cartão | Anexo Plano de replicação do Bitrix24 |
| Detalhe técnico completo de um sistema | `sistemas/<Sistema>.md` |

### Legenda usada em todo o manual

**Critério do dono (06/12/2026): nenhum sistema está em produção; todos estão em implantação.** Por isso o manual avalia o que está **construído**, não o uso. Tabela vazia, "0 uso", dados de teste ou kanban parado **não** são falha. Números de registros só aparecem como prova de que algo já foi exercitado (por exemplo, "exercitado em teste: 160 análises de teste"). Os cartões das SPAs do Bitrix são **de teste** (DD-91): a contagem deles não prova uso real e não serve para priorizar.

Só existem cinco marcas de situação:

| Marca | Significa |
|---|---|
| **[CONSTRUÍDO]** | Existe no código e já foi exercitado (teste, dado de teste ou execução registrada). |
| **[CONSTRUÍDO, SEM TESTE]** | Existe no código, mas nunca foi exercitado de ponta a ponta. |
| **[PARCIAL]** | Parte está construída; o texto diz o que falta. |
| **[A CONSTRUIR]** | Só existe no plano. |
| **[DEFEITO]** | Está construído, mas o código faz a coisa errada (ex.: envia ao banco antigo); o texto diz o quê e onde (arquivo:linha). |

Outras indicações:

| Indicação | Significa |
|---|---|
| **NÃO VERIFICADO** | Não foi possível comprovar (precisa de acesso a produção, ao Bitrix logado ou de confirmação do dono). |
| **ALVO** | Como o dono definiu que deve funcionar (desenho final). |
| **HOJE** | Como está no código/operação em 06/12/2026. |
| **CONFLITO NAS DECISÕES DO DONO** | Duas decisões ou regras do próprio dono dizem coisas diferentes. O manual não escolhe: registra e manda para a Parte 10. |

**Como citar decisões e prazos:**

| Código | Significa |
|---|---|
| **DD-01…DD-nn** | Decisões do dono registradas na Parte 10 deste manual |
| **plano-Dnn** | Decisões dos planos antigos (as 60 decisões que o dono respondeu em 25–26/11/2026, no planejamento de sistemas novos) |
| **RN-nn** | Regras de negócio do dono (RN-01 a RN-36, 26/11/2026) |
| **Dia 1, Dia 2…** | Dias de prazo (nunca "D1", para não confundir com decisão) |
| **DEC-nn** | Decisões que travam cartões do plano de replicação do Bitrix (DEC-01 a DEC-19; Parte 10.2.6) |
| **RB-nnn · FA-nn · P-nn** | Cartões do plano de replicação · falhas da arquitetura · passos da jornada do pedido (P01–P45 e P32b). Todos os códigos e onde procurar cada um: `LEIA-PRIMEIRO-AGENTES-IA.md` §4 |

> **Importante sobre "HOJE":** os números de registros vêm das auditorias registradas nos próprios repositórios (21/11 a 05/12/2026) e de consultas só de leitura feitas na validação de 06/12, não de uso real em produção. **Exceções:** Bitrix24 (Parte 8.5) e n8n (Parte 8-B) foram consultados ao vivo, só leitura, em 06/12/2026.

---

# PARTE 1 — O ECOSSISTEMA EM UMA PÁGINA

## 1.1 A ideia central

A Promo Brindes vende **brindes corporativos personalizados (B2B)**. Cada pedido passa por muitas mãos: vendedor, artes, financeiro, compras, logística, expedição, triagem, gravação, manuseio, faturamento e pós-venda — em **dois polos**: **Rio Verde (GO)**, o escritório, e **São Paulo (SP)**, a operação/fábrica.

Antes dos sistemas próprios, esse caminho foi desenhado no **Bitrix24** (124 SPAs; 452 funis e 3.263 etapas na auditoria de 27/11/2026; ao vivo em 06/12: 456 funis pela API, 458 na lista das telas e 3.227 etapas — Parte 8.5). O Bitrix24 **será aposentado** ao final da implantação: sai de toda integração e fica como arquivo só de leitura; nada de processo migra (plano-D9; DD-02). No lugar dele, cada departamento ganha um sistema próprio e **os sistemas conversam diretamente entre si**, com estas regras do dono:

1. **O Promo Champions V2.1 é o centro: ele é o dono do pedido** (arquitetura aprovada pelo dono em 25/11/2026; DD-01). Todo pedido nasce nele (a partir do orçamento aprovado) e todos os outros sistemas recebem o pedido — ou o item, que é a unidade que anda pela operação — dele e **devolvem o status** para ele. O vendedor acompanha tudo de lá.
2. **Cada informação tem um único dono** (um único banco). Os outros sistemas **leem** do dono; nunca recadastram (DD-03). O CNPJ é a chave que liga os cadastros entre sistemas (plano-D34). (Parte 2.)
3. **Toda comunicação por WhatsApp e chat** — com o cliente, com fornecedor, com transportadora e **interna entre colaboradores**, humana ou automática — passa pelo **Zapp Web V2**. Cada vendedor tem o seu número de WhatsApp (plano-D7) e o Zapp só transporta as mensagens: os robôs moram no Fator X (plano-D27). **Voz** (ligações) fica no **Hello V3** (plano-D8). **E-mail:** o **Fuxico V2** liga o Gmail ao Champions e ao Supply (DD-03; o conflito com o plano-D8 foi resolvido a favor da DD-03, ver DD-35). Toda interação — WhatsApp, e-mail, voz, ligação de WhatsApp e SMS — fica registrada no Singu para sempre (DD-45).
4. **Todo agente de IA** de qualquer sistema é criado, gerenciado e treinado no **Fator X V2**, que é o serviço central de IA (plano-D22; RN-29). Cada vendedor tem o seu agente, e cada usuário tem uma cota mensal de uso de IA (RN-28).
5. **Os sites** (Promo Brindes V1, Promo Brindes Premium V1, Brindes Sicoob V2) são a porta de entrada do **cliente**; não são sistemas internos (DD-04). **Atenção:** o portal Brindes Sicoob V2 já faz orçamento, pedido, aprovação, arte, cobrança e envio por conta própria, sem falar com o Champions. Se esses pedidos passam a nascer no Champions é a DD-19 (Parte 10).
6. **O Financeiro libera três vezes:** o crédito antes da formalização, o pagamento ao fornecedor antes da compra e o faturamento antes do despacho (fluxo descrito pelo dono em 26/11/2026). O Financeiro paga e o Supply só pede (plano-D1). Regras do crédito ao cliente: RN-07 a RN-10. Pagamento ao fornecedor: até 50% de sinal e o saldo só depois da triagem aprovada (RN-21).
7. **O pedido só vale com o "de acordo" do cliente por e-mail corporativo.** WhatsApp não formaliza; só dispara o reenvio do e-mail (RN-24).

## 1.2 Mapa do ecossistema

```mermaid
flowchart LR
  subgraph CLIENTE["Cliente"]
    SITES["Sites: Promo Brindes V1 · Premium V1 · Brindes Sicoob V2"]
  end
  subgraph MESTRES["Donos de dados mestres"]
    SINGU["SINGU V2\nclientes · fornecedores · transportadoras\n(empresas, contatos, telefones)"]
    GIFTS["PROMO GIFTS V4\nprodutos · personalização · orçamento"]
    DP["DEPARTAMENTO PESSOAL V3\ncolaboradores · cargos · departamentos"]
    FX["FATOR X V2\nagentes de IA de todos os sistemas"]
  end
  subgraph COMUNICACAO["Comunicação"]
    ZAPP["ZAPP WEB V2\nWhatsApp + chat interno\n(cliente, fornecedor, interno)"]
    HELLO["HELLO V3\ntelefonia"]
    FUX["FUXICO V2\nGmail → informações aos sistemas"]
  end
  subgraph CAPTACAO["Captação"]
    LUX["PROMO LUX V2\nbusca empresas ICP"]
    SM["Sales Machine V1\n(será portado ao Champions)"]
  end
  CHAMP["PROMO CHAMPIONS V2.1\nDONO DO PEDIDO\npipeline · orçamento enviado · pedido · status · pós-venda · metas · comissão"]
  subgraph OPERACAO["Operação do pedido"]
    DESIGN["PROMO DESIGN V2\nmockup · fechamento de O.S."]
    FIN["PROMO FINANCE V2\ncrédito · pagar · receber · NF · boleto · cobrança"]
    SUP["PROMO SUPPLY V2\ncotação · compra · acompanhamento no fornecedor"]
    LOGGI["LOGGI FLOW V2\nfrete · coleta · expedição · rastreio"]
    LALA["LALAMOVE V2\ncorridas urbanas SP"]
    EST["ESTOKI V2\nrecebimento · triagem · armazenagem · expedição física"]
    FAST["FAST GRAVAÇÕES V2\ngravação · manuseio · embalagem"]
  end
  subgraph PESSOAS["Pessoas e gestão"]
    TASK["TASK GIFTS V2"]
    VISAO["VISÃO V2\ncâmeras/IA"]
    SENT["SENTINELA V2\nmonitoramento"]
    MATCH["MATCH\nrecrutamento"]
    MULTI["MULTIPLIXE V2\ntreinamento"]
  end

  LUX -->|cadastra empresas/contatos ICP| SINGU
  SITES -->|lead / pedido de orçamento| CHAMP
  SITES -.->|lê catálogo| GIFTS
  SINGU -->|telefones/WhatsApp| ZAPP
  SINGU -->|telefones| HELLO
  SINGU -->|cliente| GIFTS
  SINGU -->|cliente/fornecedor/transportadora| CHAMP
  GIFTS -->|orçamento + itens + gravação| CHAMP
  GIFTS -->|briefing de layout| DESIGN
  DESIGN -->|mockup| GIFTS
  CHAMP -->|envio da proposta, follow-up, formalização| ZAPP
  FUX -->|informações do Gmail| CHAMP
  FUX -->|informações do Gmail| SUP
  CHAMP -->|crédito solicitado| FIN
  FIN -->|crédito decidido| CHAMP
  CHAMP -->|item do pedido| DESIGN
  CHAMP -->|item do pedido| SUP
  DESIGN -->|"O.S. fechada — HOJE desligado desde 03/12; destino pendente DD-11 (recomendação: externa e fabricado → Supply, RB-068); cópia no Design (DEC-05)"| SUP
  DESIGN -->|O.S. gravação interna| FAST
  SUP -->|pedido de pagamento| FIN
  SUP -->|coleta autorizada| LOGGI
  LOGGI -->|corrida urbana| LALA
  LOGGI -->|coleta realizada| EST
  EST -->|triagem ok| FAST
  FAST -->|gravado/embalado| EST
  EST -->|pedido completo / romaneio| LOGGI
  LOGGI -->|frete selecionado| FIN
  FIN -->|NF autorizada| EST
  LOGGI -->|entregue + comprovante| CHAMP
  FIN -->|título pago| CHAMP
  DP -->|colaboradores/cargos| TASK
  DP -->|colaboradores| VISAO
  DP -->|colaboradores| SENT
  FX -.->|agentes de IA| CHAMP
  FX -.->|agentes de IA| ZAPP
  SUP -.->|status da compra| CHAMP
  EST -.->|status físico| CHAMP
  FAST -.->|status de produção| CHAMP
```

> O diagrama mostra o **ALVO** (38 setas). Na Parte 9 está, seta por seta, o que já existe hoje. Duas setas pedem atenção: **Design → Supply** foi construída e **desligada de propósito em 03/12/2026** (a O.S. hoje só vai ao Fast; para onde ela deve ir é a DD-11); **DP → Visão** é ALVO — hoje o Visão não lê o DP.
>
> **Integrações entre sistemas, no critério de construção:** nenhuma foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o **crédito Champions ⇄ Finance [PARCIAL]**: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao Champions está construída e **nunca foi testada**. Outras três estão construídas pela metade **[PARCIAL]**: o item do pedido vai do Champions ao Supply, mas sem valor nem prazo e sem volta (nada novo chega desde 26/11; o plano-D12 manda pausar o envio até o pedido levar os ids); a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o Gifts lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas a fila de envio está parada à espera de 2 segredos que só o dono cadastra (DD-23). Todo o resto está **[A CONSTRUIR]** ou com **[DEFEITO]** (Parte 9).

### 1.2.1 A jornada completa do pedido (em texto)

O caminho do pedido, fase por fase, com o sistema de cada passo (ALVO). A ordem segue o fluxo descrito pelo dono em 26/11/2026. O detalhe de cada passo, com quem faz e a situação HOJE, está na Parte 3.

```text
FASE 0 — CAPTAÇÃO (Rio Verde)
  P01 Achar empresa do perfil ideal ......... Lux → Singu
  P02 Distribuir carteira ................... Singu
  P03 Prospectar · P04 Lead do site · P05 1º contato
                                              Champions · sites · Zapp · Hello
        │
FASE 1 — ORÇAMENTO (Rio Verde)
  P06 Oportunidade .......................... Champions
  P07 Montar orçamento ...................... Gifts
  P08–P09 Layout/mockup e revisão ........... Design → Gifts
  P10 Proposta pronta ....................... Gifts → Champions
  P11–P13 Enviar, follow-up, decisão ........ Champions + Zapp
        │
FASE 2 — PEDIDO (Rio Verde)
  P14 Converter em pedido ................... Champions
  P15 Validar cadastro ...................... Champions lendo Singu
  P16 Crédito (1ª liberação do Financeiro) .. Finance
  P17 Formalizar por e-mail corporativo ..... Champions (RN-24)
  P18 Separar em itens ...................... Champions
  P19 Conta a receber + planejamento de frete Finance + Loggi
        │
FASE 3 — O.S. E COMPRA (Rio Verde) — material liso: O.S. e compra ao mesmo tempo;
         fabricado: O.S. fecha antes da compra
  P20 Fechar O.S. ........................... Design
  P21–P22 Cotar e comprar ................... Supply
  P23 Pagar fornecedor (2ª liberação) ....... Finance
  P24–P25 Acompanhar e liberar coleta ....... Supply
        │
FASE 4 — FRETE DE ENTRADA (fornecedor → SP)
  P26–P27 Escolher modal, cotar, coletar .... Loggi (corrida urbana: Lalamove)
        │
FASE 5 — OPERAÇÃO EM SÃO PAULO
  P28 Receber e conferir .................... Estoki
  P29–P30 Triagem e armazenagem ............. Estoki
  P31–P32 Gravar (interna) .................. Fast
  P32b Gravação terceirizada ................ Supply + Loggi/Lalamove
  P33 Manusear e embalar .................... Fast
  P34 Pedido completo e romaneio ............ Estoki
        │
FASE 6 — FATURAR E EXPEDIR
  P35 Cotar frete final ..................... Loggi
  P36 Faturar: nota e boleto (3ª liberação) . Finance
  P37 Despachar ............................. Estoki + Loggi
  P38–P39 Rastrear e entregar ............... Loggi / Lalamove
        │
FASE 7 — DEPOIS DA ENTREGA
  P40 Cobrar e dar baixa .................... Finance (+ Zapp)
  P41 Pagar frete e conciliar ............... Loggi → Finance
  P42–P43 Pós-venda e ocorrências ........... Champions
  P44 Comissão .............................. Champions → Finance
  P45 Recompra e carteira ................... Singu + Champions

Em todos os passos, o sistema que trabalha devolve o status ao Champions.
```

## 1.3 Os sistemas e o papel de cada um (resumo)

Fonte do papel: arquitetura aprovada pelo dono em 25/11/2026 e decisões do dono (DD-03 de 06/12 e as plano-Dnn citadas). **Marcados com \*:** papel tirado do dossiê; o dono ainda não confirmou.

| Camada | Sistema | Papel (ALVO) | Departamento dono | Quem usa no dia a dia |
|---|---|---|---|---|
| **Centro** | **Promo Champions V2.1** | Dono do pedido: pipeline, envio do orçamento, follow-up, aprovação por e-mail, conversão em pedido, acompanhamento de todas as etapas, pós-venda, metas, ranking e gamificação de vendas (plano-D24), comissão, histórico de vendas | Comercial | Closers, SDR, Coordenação comercial, Diretoria |
| Dados mestres | **Promo Gifts V4** | Dono de produtos e de **como cada produto pode ser personalizado** (técnicas, locais, cores, preços de gravação); monta o orçamento | Produtos | Closers (orçamento), time de Produtos/Compras (cadastro) |
| Dados mestres | **SINGU V2** | Dono de **clientes, fornecedores e transportadoras** (empresas e contatos, telefones, WhatsApp, e-mail, carteira por vendedor, enriquecimento). Transportadoras no Singu pela DD-03 (o plano-D34, que punha no Loggi, foi superado: DD-36). Guarda para sempre toda interação com o contato (DD-45) e recebe o que o Lux acha em fontes públicas (DD-46) | Comercial – Inteligência de Dados | Inteligência de Dados, SDR, Closers, Compras, Logística (consulta) |
| Dados mestres | **Departamento Pessoal V3** | Dono de **colaboradores, cargos e departamentos**; admissão, ponto, folha, férias, desligamento, recrutamento; absorve o People Hub e o My Place sem perder nada (plano-D25, plano-D26, RN-31); dá e tira o acesso a todos os sistemas (plano-D36) | DP / RH | DP, RH, gestores |
| Plataforma | **Fator X V2** | Fábrica de **agentes de IA** de todos os sistemas (criar, gerenciar, treinar) e serviço central de IA (plano-D22, plano-D27, RN-29) | TI | TI, dono |
| Comunicação | **Zapp Web V2** | **Toda** a comunicação por WhatsApp e chat com clientes, fornecedores, transportadoras e **comunicação interna**, humana ou automática; um número por vendedor (plano-D7); tela ajustada a cada departamento (RN-30). E-mail: ver conflito na regra 3 de 1.1 | Comercial / todos | Todos |
| Comunicação | **Hello V3** | Telefonia (ligações, discador, gravação), lendo telefones do Singu (plano-D8) | Comercial | SDR, Closers |
| Comunicação | **Fuxico V2** | Lê o Gmail e entrega informações aos sistemas (Champions, Supply etc.) (DD-03). O conflito com o plano-D8, que punha o e-mail no Zapp, foi resolvido a favor da DD-03 (DD-35) | Comercial | Closers, Compras |
| Captação | **Promo Lux V2** | Encontra empresas e contatos que se encaixam no ICP e **cadastra no Singu**; operado só pela coordenação comercial e pela inteligência comercial — o vendedor não entra no Lux (RN-27) | Comercial – Inteligência de Dados | Inteligência de Dados, LDR |
| Captação | Sales Machine V1 | Prospecção; será **portado para dentro do Champions** (plano-D21; DD-05) | Comercial | SDR |
| Operação | **Promo Design V2** | Criação de **mockup/arte** (pré-venda) e **fechamento de O.S.** (pós-venda) | Artes | Coordenação de Criação, Designers, Arte-finalistas |
| Operação | **Promo Finance V2** | Análise de crédito, contas a pagar (autoriza e paga o fornecedor — plano-D1), contas a receber, NF, boleto, cobrança, conciliação, controladoria, tributário; patrimônio, suprimentos internos e assinaturas (RN-32) | Financeiro | Diretoria Financeira, Faturamento, Contas a Pagar/Receber, Controladoria |
| Operação | **Promo Supply V2** | Compras: cotação, seleção de fornecedor, ordem de compra, acompanhamento de produção no fornecedor, homologação, gravação terceirizada, liberação para coleta | Compras | Coordenação e Analistas de Compras |
| Operação | **Loggi Flow V2** | Logística: decide o modal, cota frete (entrada e saída), coleta no fornecedor, despacho, rastreio, comprovante de entrega; aciona o Lalamove (plano-D2) | Logística | Coordenação de Logística, Compras-Logística, Expedição |
| Operação | **Lalamove V2** | Executa as corridas urbanas em SP (coleta em fornecedor/gravadora e entregas rápidas), acionadas pelo Loggi (plano-D2) | Logística | Logística |
| Operação | **Estoki V2** | Recebimento físico, conferência, triagem/controle de qualidade, armazenagem endereçada, reserva por pedido, conferência final, romaneio e expedição física (plano-D5) | Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP) | Expedição Entrada/Saída, Triagem, Estoquista |
| Operação | **Fast Gravações V2** | Gravação (fila por técnica/estúdio/máquina, registro e aprovação da primeira peça de toda O.S. — DD-39 —, perdas) e **manuseio/embalagem** (plano-D32) | Gravação / Manuseio (SP) | Coordenação, técnicos e auxiliares |
| Pessoas | Task Gifts V2 | **Gamificação** (pontos por tarefa concluída no prazo; perde pontos com atraso); **não é sistema de tarefas** — as tarefas ficam no módulo de cada sistema e no Zapp (DD-88; TG-01; DEC-15 pendente). A gamificação de **vendas** fica no Champions (plano-D24) | Gestão | Todos |
| Pessoas | Visão V2 | Videomonitoramento com IA (câmeras, reconhecimento facial, EPI) usando as pessoas do DP (ALVO, DD-03; hoje não lê o DP) | TI / Direção | TI, Direção |
| Pessoas | Sentinela V2 | Monitoramento de estações e celulares de colaboradores, ligado ao DP (DD-03) | TI / Direção | TI, Direção |
| Pessoas | Match \* | Recrutamento (pendente: Match ou módulo do DP V3 — DD-09) | RH | RH |
| Pessoas | Multiplixe V2 \* | Treinamento interno (cursos, playbooks, gamificação) | RH | Todos |
| Sites do cliente | Promo Brindes V1 · Promo Brindes Premium V1 · Brindes Sicoob V2 | Vitrines e portais que o **cliente** acessa: catálogo (do Gifts), pedido de orçamento, área do cliente (DD-04). **Atenção:** o Brindes Sicoob V2 já faz orçamento, pedido, aprovação, arte, cobrança e envio por conta própria, sem falar com o Champions — é o maior pedido paralelo fora do centro (DD-19, pendente) | Marketing / Comercial | Clientes (o Sicoob também é usado pelo vendedor) |
| Em uso hoje, a substituir | Painel Financeiro, Painel Compras, Painel Cotações e Fechamento Artes (painéis da VPS) | É onde a nota fiscal, os pagamentos, as cotações e o fechamento de O.S. acontecem hoje. O dono mandou absorver as regras deles nos sistemas novos e depois desligá-los (plano-D30); só os títulos em aberto migram (plano-D31) | Financeiro, Compras, Artes | Equipes atuais |
| Fora do fluxo do pedido | Brindes Web V1 (BrindesHub), Promo Hub \*, Tributus (virou módulo do Finance), Cérebro, hermes-promo, People Hub / My Place (entram no DP — plano-D25, plano-D26) | Ver Parte 6 | — | — |
| Sem ficha neste manual | Zapp Web V3 (o V2 é o definitivo; o V3 é congelado e aposentado depois do porte das melhorias — plano-D20), Evolution_Api_Stack (servidor de WhatsApp; no ALVO só o Zapp fala com ele), Singu V1, promo-site-porto | Papel resumido aqui; demais detalhes NÃO VERIFICADO | — | — |

## 1.4 Os 10 achados que mais importam (resumo executivo)

1. **[DEFEITO] O orçamento sai do Gifts, mas não chega ao vendedor no Champions.** A ponte envia ao banco antigo do Champions (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`) e, mesmo no banco certo, leva só o cabeçalho (sem itens, técnica, cores, arquivos) para uma tabela que só aparece numa tela de administrador. Correção completa na Gifts #4529 (aberta em 06/12; antes de mesclar, o dono confere o segredo e o mapa de vendedores — DD-123); a #4523, que só trocava o endereço, foi fechada.
2. **[A CONSTRUIR] As etapas do pedido não voltam para o Champions.** Ele mostra Criado → Confirmado → Em preparação → Enviado → Entregue, mas nenhum sistema grava além de "Confirmado" e dos eventos de crédito.
3. **Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta.** A mais adiantada é o crédito Champions ⇄ Finance **[PARCIAL]**: ida construída e exercitada em teste; volta construída e nunca testada. O item vai do Champions ao Supply sem valor e sem volta, e a O.S. pronta do Design cria ordem no Fast sem o arquivo (detalhe na nota do mapa, 1.2).
4. **[A CONSTRUIR] Nenhum sistema consegue mandar mensagem pelo Zapp:** a porta de entrada para outros sistemas (API pública) está desligada e o Zapp só aceita envio de uma pessoa logada nele. Enquanto isso, **pelo menos 9 sistemas** têm código para mandar WhatsApp direto pela Evolution, sem o Zapp (Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, Lalamove como reserva e Match); o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; e 4 automações de alerta do n8n também mandam direto (Parte 2.3; Parte 7 §5).
5. **Cadastros duplicados e escrita fora do dono:** Champions tem tabela própria de clientes; Zapp tem contatos próprios; Estoki digita fornecedor e cliente em texto livre; Supply tem fornecedores próprios; Task Gifts, Sentinela, Visão, Hello, Zapp e Fuxico têm cadastro próprio de pessoas; o DP V3 ainda não tem a lista oficial de departamentos e cargos carregada. Além disso, **quatro sistemas conseguem gravar ou copiar direto nos bancos dos donos** — o DataHub do Fator X, as pontes do Gifts e do portal Sicoob (no Singu) e o Sentinela (Singu, DP e Gifts, com a chave de administrador de cada um). (Parte 2.)
6. **[A CONSTRUIR] A operação física de SP (recebimento → triagem → gravação → manuseio → expedição) não tem ligação automática entre os passos**, nem no Bitrix. No Estoki, aprovar a triagem ainda não avisa ninguém; no Fast, a ordem pode entrar na fila antes de o material chegar.
7. **NF e boleto reais saem hoje do Painel Financeiro da VPS + n8n + Bling.** No Finance V2, a emissão de NF está **[PARCIAL]**: a tela existe, mas está desligada de propósito até a homologação com a SEFAZ (`Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219`). O boleto Asaas está **[CONSTRUÍDO, SEM TESTE]**: aponta para o Asaas de produção, atrás de um interruptor, e nunca foi configurado.
8. **[A CONSTRUIR] Loggi Flow V2 e Lalamove V2 ainda não se falam**, e nenhum dos dois tem ligação com o Estoki ou o Champions. O Loggi tem uma integração própria com a Lalamove, que duplica o Lalamove V2. O Lalamove V2 já foi exercitado em teste (50 pedidos de 29/07 a 27/08/2026). Na implantação, o frete continua no Bitrix + n8n + planilha.
9. **12 sistemas ainda têm alguma ligação com o Bitrix24:** 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance, Fast, Loggi, Lalamove, DP), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello só lê contatos. O portal Sicoob parou de chamar o Bitrix na tela em 28/11, mas as funções continuam publicadas. Quais ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam. Isso contraria a aposentadoria do Bitrix (plano-D9) e cria risco de dado duplicado.
10. **[A CONSTRUIR] Não existe painel de diretoria** em nenhum sistema (o Visão V2 é videomonitoramento, não BI). Onde ele fica é decisão do dono (DD-08, pendente).

A Parte 9 transforma isso num plano de conexão em ondas.
