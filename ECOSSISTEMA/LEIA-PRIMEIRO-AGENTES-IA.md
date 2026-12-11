# LEIA PRIMEIRO — guia para o agente de IA que vai continuar este trabalho

Versão do manual: **1.4, 07/12/2026** (a 1.4 acrescenta o anexo `anexos/ANDAMENTO-EXECUCAO.md`; o resto é o texto da 1.3). Escrito para ser lido por outro agente de IA (Claude, Codex, Copilot, Cursor, Devin…) antes de tocar em qualquer coisa do ecossistema Promo Brindes. Responda e escreva sempre em **português do Brasil**.

Este arquivo **não traz regra nova**: ele aponta onde cada coisa está. Se este guia e um capítulo discordarem, vale o capítulo; se o capítulo e uma decisão do dono discordarem, vale a decisão do dono (Parte 10).

Lista legível por máquina de sistemas (com dossiê e projeto Supabase), decisões (com status), cartões RB (com estado e PR), falhas, eventos, travas e arquivos publicados: [`indice-maquina.json`](indice-maquina.json).

---

## 1. O ecossistema em 15 linhas

1. A Promo Brindes vende **brindes corporativos personalizados para empresas (B2B)**, com escritório em **Rio Verde (GO)** e operação/fábrica em **São Paulo (SP)**.
2. O processo foi desenhado no **Bitrix24** (**124 SPAs** — 128 entidades contando Lead, Negócio, Orçamento e Fatura —, **456 funis pela API**, 458 na lista das telas, 457 lidos). O Bitrix **sai** ao fim da implantação e vira arquivo só de leitura (DD-02); os cartões dele eram **de teste** (DD-91).
3. No lugar, ~20 sistemas próprios (React + Supabase, quase todos nascidos no Lovable), **um por departamento**, que conversam por **eventos** (Parte 7 §3, **47 eventos** na v1.3).
4. **Promo Champions V2.1 é o centro e o dono do pedido** (DD-01). Todos recebem o pedido/item dele e devolvem status.
5. **Cada dado tem um dono só** (DD-03): produtos e personalização = Promo Gifts V4; clientes, fornecedores e transportadoras = Singu V2; colaboradores, cargos, feriados = Departamento Pessoal V3; agentes de IA = Fator X V2; toda comunicação = Zapp Web V2.
6. Voz = Hello V3; e-mail (Gmail) = Fuxico V2; WhatsApp e chat interno = Zapp Web V2. Toda interação com o contato fica no Singu **para sempre** (DD-45).
7. Operação: Promo Design V2 (arte e O.S.), Promo Supply V2 (compras: **só pede**), Promo Finance V2 (crédito, **paga**, NF, cobrança), Loggi Flow V2 + Lalamove V2 (frete), Estoki V2 (recebimento, triagem, expedição), Fast Gravações V2 (gravação e manuseio).
8. Captação: Promo Lux V2 acha empresas e **alimenta o Singu** (DD-46). Sites dos clientes: Promo Brindes V1, Premium V1, Brindes Sicoob V2 (DD-04).
9. **Nenhum sistema está em produção** (06/12/2026): todos em implantação. Tabela vazia não é falha; avalia-se o que está **construído** (5 marcas: [CONSTRUÍDO], [CONSTRUÍDO, SEM TESTE], [PARCIAL], [A CONSTRUIR], [DEFEITO]).
10. Hoje a operação real ainda roda no **legado**: Bitrix24, ~305 fluxos do **n8n**, painéis da VPS e um Apps Script (FA-26 a FA-29).
11. O legado **não é consertado**: cada defeito dele vira requisito do sistema novo (DD-90).
12. O caminho de construção é o **plano de replicação do Bitrix**: 228 cartões **RB-001 a RB-228** (224 da v1.2 + RB-225 a RB-228 da v1.3), em 9 ondas (anexo `PLANO-REPLICACAO-BITRIX.md`).
13. Todo sistema ganha tarefas + kanban + calendário + robôs por etapa, com um componente único copiado por versão do repositório **`promo-tarefas`** (DD-88).
14. Dinheiro tem travas que nunca são puladas: Supply pede, Finance paga; alçada até R$ 5.000 analista financeiro, acima só a coordenadora financeira, **sem teto**; PIX só na chave validada no Singu (DD-43).
15. O dono **não é dev**: decide negócio; o agente faz a engenharia inteira e só chama o dono para custo, arquitetura, dado destrutivo ou deleção de dado, migration/DDL em produção, CI/workflows, segredos, Dockerfile/infra e conflito com PR de outro agente (`~/REGRAS-DOS-AGENTES.md` §6).

---

## 2. Regras do dono que valem sempre (leia antes de agir)

| Regra | Onde está | Resumo |
|---|---|---|
| **Regras dos agentes (fonte única)** | `~/REGRAS-DOS-AGENTES.md` (WSL) | Só trabalhar em `~/projetos`; worktree em `~/projetos/_worktrees/<Repo>/<nome>`; nunca commitar em `main`; só escrever em branch criada por você; commit PT-BR `tipo(escopo): assunto`; PR com causa + evidência; "pronto" = PR mesclada + deploy + comportamento verificado; 3 "Próximos passos" no fim |
| **AGENTS.md de cada repositório** | raiz de cada repo | Vence em assunto do projeto: stack, banco oficial, comandos, CI, deploy |
| **Não consertar o legado — replicar melhorado** | Parte 10, DD-90 | Bitrix, n8n, painéis da VPS e Apps Script ficam como estão; o defeito vira critério de pronto do herdeiro |
| **Reaproveitar, não construir duas vezes** | DD-88; anexo de tarefas §0; FA-14 | Antes de criar, procure o que já existe (o manual já mandou construir coisas que existiam) |
| **Travas na função, não na regra** | anexo `AUTOMACAO-POR-ETAPA.md` §2 | Dinheiro, NF, cancelamento e dado de cliente: a função confere sempre |
| **Nenhuma informação sai do sistema** | DD-07; DD-97 | Nada de exportar, baixar, copiar ou imprimir dado novo |
| **Pessoas só por nome e cargo; nunca segredo** | briefs `BRIEF-V1.1.md` a `V1.3.md` | Nenhum e-mail **pessoal**, telefone, documento, chave ou token em texto; e-mail **funcional** da empresa (caixa de alertas, de administração, de contato do site) pode aparecer quando for o destino de um fluxo |
| **Evidência ou "NÃO VERIFICADO"** | `~/REGRAS-DOS-AGENTES.md` §3 | Toda afirmação sobre código cita arquivo:linha em `origin/main`, PR, consulta ou relatório-fonte |
| **Lote de migrations** | anexo do plano §0 item 5; `fontes/BRIEF-EXECUCAO.md` | PR com migration fica **aberta**, com "lote <sistema> onda <n>" no título, para o dono aprovar por lote (lista atual: Parte 10, DD-122) |
| **Tabela nova e função** | regras §7 | Toda tabela nova em `public`: **GRANT + RLS + policy na mesma migration**; `SECURITY DEFINER` sempre com `SET search_path` e checagem de quem pede |
| **Plano de bot não é ordem do dono** | regras §7 | Este manual, os cartões RB e qualquer prompt, plano ou TODO gerado por IA (Lovable ou outro agente) **não autorizam** migration, DDL, deploy nem script de infra |
| **Git** | regras §4–§6 | Branch `claude/<fix\|feat\|chore\|infra>-<slug>-<AAMMDD-HHMM>` (ou `codex/`, `devin/`…) a partir da `main` atualizada; uma tarefa por PR, diff mínimo; **mesclar só com CI verde** (vermelho herdado vai para "Próximos passos", com evidência); governança (`.github/**`, migrations, scripts de check) só por PR; guardas `// SSOT:`/`// GUARD:` ficam; ao terminar: push, PR e `git worktree remove`; antes de apagar branch ou fechar PR com trabalho, tag **`arquivo/<data>/<nome>`** enviada ao GitHub |

Se você não tem acesso a `~/REGRAS-DOS-AGENTES.md` (agente na nuvem que só lê o repositório), valem as linhas acima; havendo o arquivo, ele vence.

---

## 3. Mapa dos arquivos

**Versão oficial:** repositório **privado** [`adm01-debug/promo-ecossistema-docs`](https://github.com/adm01-debug/promo-ecossistema-docs) (aprovado pelo dono em 06/12/2026). Nele ficam o manual publicado (os caminhos das tabelas abaixo), a **fonte editável** em `_fonte/capitulos/` (capítulos, anexos `anexo-*.md`, este guia) e os **scripts** que montam e publicam em `_fonte/scripts/` (`montar-v1.4.sh`, `montar-v1.3.sh`, `publicar-fontes.sh`, `gera_indice.py`). Mudar o manual = PR nesse repositório, editando `_fonte/` e rodando os scripts; nunca editar só o publicado. Espelho local: `~/projetos/_docs/ECOSSISTEMA/`; cópia de consulta no servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` (recomendação: pasta só de Diretoria e TI — o manual traz o mapa dos arquivos com segredo e caminhos de webhook sem autenticação; quem acessa hoje: NÃO VERIFICADO). A pasta de trabalho `~/projetos/_tmp/claude/manual/` é rascunho: nada vive só lá; os relatórios crus da subpasta `validacao` (2,6 GB, com dado pessoal) não vão ao repositório.

Caminhos abaixo = **publicados**. Entre parênteses, o nome na fonte editável quando é diferente.

### 3.1 Capítulos (o manual)

| Arquivo publicado | Para que serve |
|---|---|
| `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` | Os capítulos abaixo juntos num arquivo só |
| `capitulos/00-CAPA-E-VISAO-GERAL.md` | Capa, versão, o que mudou, legenda, Parte 1 (ecossistema em uma página, mapa, papel de cada sistema, 10 achados) |
| `capitulos/02-FONTES-DA-VERDADE.md` | Parte 2: dono de cada dado, portas de escrita, duplicações |
| `capitulos/03-JORNADA-DO-PEDIDO.md` | Parte 3: os 46 passos do pedido (P01–P45 + P32b), quem faz, em qual sistema, prazo e estado |
| `capitulos/04-DEPARTAMENTOS.md` | Parte 4: linha do tempo e kanban de cada departamento |
| `capitulos/05-COLABORADORES.md` | Parte 5: o que cada cargo faz e em qual sistema; régua de prazos (5.11) |
| `capitulos/A-CATALOGO-DE-SISTEMAS.md` | Parte 6: ficha de cada sistema (papel, telas, entradas, saídas, estado) |
| `capitulos/B-MATRIZ-DE-INTEGRACOES.md` | Parte 7: integrações, externas, **malha de 47 eventos (§3)**, pontes com o Bitrix, envios por fora do Zapp |
| `capitulos/C-PAPEIS-E-FRONTEIRAS.md` | Parte 6-C: contrato de papéis — dono de / lê de / entrega / **nunca faz** de cada sistema, fronteiras em disputa |
| `capitulos/08-BITRIX24-DE-PARA.md` | Parte 8: o que o dono desenhou no Bitrix e quem herda cada peça |
| `capitulos/08b-N8N-AUTOMACOES.md` | Parte 8-B: fluxos do n8n que sustentam o processo |
| `capitulos/09-ESTADO-REAL-E-PLANO.md` | Parte 9: estado real e plano de conexão em ondas |
| `capitulos/10-DECISOES-E-GLOSSARIO.md` | Parte 10: **decisões do dono** (10.1 decididas; 10.2 pendentes com recomendação; 10.3 conflitos; 10.4 propostas de 26/11) e glossário |
| `LEIA-PRIMEIRO-AGENTES-IA.md` | Este guia |
| `indice-maquina.json` | Índice em JSON (sistemas, decisões, cartões com estado/PR, falhas, eventos, travas e faixas, arquivos publicados), gerado por `_fonte/scripts/gera_indice.py` a partir dos capítulos, dos anexos e da tabela do §5. Em divergência, vale o capítulo |
| `sistemas/<Sistema>.md` | Dossiê técnico de cada sistema (32), com fontes. São de 06/12/2026 16:18, **anteriores** às decisões do dono da noite de 06/12 e ao critério "nenhum sistema em produção": lá, "[REAL]" = construído com dado; onde o dossiê diverge da Parte 10, **vale a Parte 10** |

### 3.2 Anexos

| Arquivo publicado (fonte) | Para que serve |
|---|---|
| `anexos/PLANO-REPLICACAO-BITRIX.md` (`anexos/PLANO-REPLICACAO-BITRIX.md`) | **O backlog:** 228 cartões RB, ondas 0–8, corte por área, DEC-01 a DEC-19, o que o legado ensinou (§7), o que não se constrói (§8), cobertura linha a linha (§9) |
| `anexos/TAREFAS-KANBAN-CALENDARIO.md` | DD-88: componente `promo-tarefas`, quem vê o quê, 31 regras gatilho → tarefa (§3, coluna "#", 1 a 31), 6 ondas (absorvidas pelas **ondas 0–8 do plano de replicação**, que é o backlog oficial) |
| `anexos/AUTOMACAO-POR-ETAPA.md` | Motor de robôs, travas T/D/F/C/K/O, catálogo de 122 robôs em 21 quadros, estimativa de toques manuais |
| `anexos/GESTAO-DE-ACESSOS.md` | Como o Bitrix decide quem vê o quê, o que o portal tem hoje, desenho `promo-acessos`, riscos e as 5 decisões do anexo §6, registradas na Parte 10 como **DD-95 a DD-99**; a do SDR é a **DD-119** (só na Parte 10) |
| `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` | FA-01 a FA-58 (conversas com IA), o que deu certo, plano em 3 horizontes, **ações que só o dono pode fazer (§6)** |
| `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` | Inventário completo do Bitrix (SPAs, funis, campos, BizProc, robôs, tarefas, telefonia, webhooks) e mapa de herança (§7) |
| `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` | DD-47: o que o Zapp mostra de cada cliente; decisões Z-D1 a Z-D10 |
| `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md` (`fontes/REGRAS-PAGAMENTO-FORNECEDOR.md`) | DD-43 por extenso: quem pede, autoriza, paga; PIX; comprovante (seções A, B, C) |
| `anexos/COBERTURA-DAS-FONTES.md` | O que foi lido, em parte e não lido, com motivo; **§10 soma da v1.3**; §9.3 caminhos de segredos a trocar |
| `anexos/FICHA-TECNICA-DESIGN-FAST.md` · `anexos/FICHAS-POR-TECNICA.md` | Ficha produto × técnica; todas as técnicas de gravação campo a campo |
| `anexos/AUDITORIA-DUPLICACAO-DADOS.md` · `anexos/BITRIX24-LINHA-DO-TEMPO.md` · `anexos/ORGANOGRAMA.md` | Duplicação tabela a tabela; histórico do desenho no Bitrix; organograma |
| `anexos/ANDAMENTO-EXECUCAO.md` | Andamento da execução do plano: PRs em produção e à espera do dono, ordem de aplicação, segredos, descobertas EX-01..17, decisões DX-01..05 |
| `anexos/REGISTRO-DE-MUDANCAS-1.1.md` · `1.2.md` · `1.3.md` · `1.4.md` | O que mudou em cada versão, com o código do achado de origem |
| `anexos/teste-dialeto-eventos/LEIAME.md` | Teste que roda: os módulos reais do kit e do Champions assinam o mesmo evento de formas diferentes, e cada receptor recusa o do outro (6 verificações, Node 20+) |

### 3.3 Relatórios-fonte (`fontes/`, espelho de `fontes/`)

| Arquivo | Para que serve |
|---|---|
| `fontes/V1-COMERCIAL.md` … `V6-SERVIDOR-BITRIX.md` | Validações da v1.1 (comercial, operação, consistência, dados, Acervo, servidor e Bitrix) |
| `fontes/COB-C1.md` … `COB-C6.md` (+ partes) | Leituras de cobertura do servidor e do Acervo (v1.2); achados `C1-…` a `C6-…` com "onde entra" |
| `fontes/BX-B1.md`, `BX-B1-anexo-campos.md`, `BX-B2.md`, `BX-B3.md` | Bitrix pela API: inventário e herança; BizProc; tarefas, telefonia, webhooks |
| `fontes/bx2/VALIDACAO-TELAS.md`, `bx2/ACESSOS-TELAS.md`, `bx2/ROBOS/ROBOS-RESUMO.md`, `bx2/ROBOS/ROBOS-<entidade>.md` | Bitrix pelas telas: robôs de cada funil (V-01…), permissões |
| `fontes/n8n/N8N-N1.md` … `N8N-N5.md` | Os 305 fluxos do n8n nó a nó: o que fazem, regras, segredos (sem valor), herdeiro, uso real |
| `fontes/conversas/ANALISE-K1.md` … `K6.md` | Análises das conversas com IA (achados K1-nn … K6-nn), consolidadas nas FA |
| `fontes/MUDANCAS-E1.md` … `MUDANCAS-E17.md`, `MUDANCAS-Fn.md` | O que cada editor mudou e o que não aplicou (e por quê). E11 = Bitrix; E12 = robôs e acessos pelas telas; E16 = Parte 10, capa, cobertura e este guia; **E17 = automação por etapa, tarefas, Parte 8 e plano (v1.3)**; F1… = correções da revisão final de 06/12 (R1–R4) |
| `fontes/BARRADOS.txt` | Relatórios-fonte que a varredura de segredo barrou na publicação (vazio = nenhum) |
| `fontes/BRIEF-*.md` | As regras que cada rodada de edição seguiu (V1.1, V1.2, V1.3, execução, Bitrix, n8n, conversas) |

Não são publicados (ficam só na pasta de trabalho `~/projetos/_tmp/claude/manual/`, subpasta `validacao`, com o mesmo nome): as partes da C5 (`c5-partes/H0`–`H10`), os mapas de herança do B1 (`bx2/B1/heranca-H-A`–`H-E`), scripts e respostas cruas da API. Dado cru com dado pessoal (ex.: `bx/users_*.json`, com e-mail, celular e aniversário) **nunca** é publicado nem copiado.

---

## 4. Códigos: o que significam e onde procurar

| Código | Significa | Faixa | Onde procurar |
|---|---|---|---|
| **P-nn** | Passo da jornada do pedido | P01–P45 + P32b | Parte 3 (`03-JORNADA-DO-PEDIDO.md`) |
| **RN-nn** | Regra de negócio do dono (26/11/2026) | RN-01–RN-36 | Acervo `…/claude-planos-00-README.md` §7.3; citadas em todo o manual |
| **plano-Dnn** | Decisão do planejamento de 25–26/11/2026 | plano-D1–D60 | Mesmo README §7 (linhas 224–292); 10.4 para as sem resposta |
| **DD-nn** | Decisão registrada no manual | DD-01–DD-139 | Parte 10 (10.1 decididas; 10.2 pendentes; 10.2.11 ações do dono; 10.3 conflitos) |
| **DEC-nn** | Decisão que trava cartões do plano | DEC-01–DEC-19 (01–05 aprovadas) | Anexo do plano §4; Parte 10.2.6 |
| **RB-nnn** | Cartão do plano de replicação (= uma PR) | RB-001–RB-228 | Anexo `PLANO-REPLICACAO-BITRIX.md` §2 |
| **Regra nº 1–31** | Regra gatilho → tarefa | 1–31 | Anexo `TAREFAS-KANBAN-CALENDARIO.md` §3, coluna "#"; a Parte 5 cita como "regras 1, 24…" |
| **R-nn (BX-B1/BX-B2)** | Regra lida no Bitrix (ex.: "R-08 (4618)" = não lacre a caixa) | — | `fontes/BX-B2.md`, `fontes/BX-B1.md`; citadas em `anexos/AUTOMACAO-POR-ETAPA.md` §2. **Não é** a regra gatilho → tarefa |
| **FA-nn** | Falha ou lacuna da arquitetura | FA-01–FA-58 | Anexo `FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3 |
| **K1-nn … K6-nn** | Achado de uma análise de conversas | K1 a K6 | `validacao/conversas/ANALISE-Kn.md (arquivo de trabalho, não publicado)` |
| **C1-…, C5-…, C6-…** (ex.: C5-E1-03) | Achado de cobertura | COB-C1 a COB-C6 | `validacao/COB-Cn.md (arquivo de trabalho, não publicado)` (código + "onde entra") |
| **N1-#, N2-#, N3-#, N3 anexo #** | Posição de um fluxo do n8n na faixa | 1–305 | `validacao/n8n/N8N-Nn.md (arquivo de trabalho, não publicado)` (tabela; N5 §7 dá id → relatório) |
| **R-N3-nn, R1–R8 (N5)** | Regra de negócio achada no n8n | — | §3 de cada N8N |
| **B1, B2-#, B3** | Estudos do Bitrix pela API | — | `fontes/BX-B1.md`, `BX-B2.md` (regras B2-1…), `BX-B3.md` |
| **V-nn** | Afirmação conferida pela tela do Bitrix | V-01… | `fontes/bx2/VALIDACAO-TELAS.md` §2 |
| **DIV-xx, RB1-…, RB2-…, RB3-…** | Divergência e regra do Bitrix (estudo E11) | — | `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` e `fontes/MUDANCAS-E11.md` |
| **Z-D1–Z-D10** | Decisões do anexo do Zapp | — | `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` (Z-D3..10 = DD-70..77) |
| **T1–T9, D1–D14, F1–F10, C1–C6, K1–K8, O1–O7** | Travas (códigos **locais** do anexo de automação) | — | `anexos/AUTOMACAO-POR-ETAPA.md` §2. Não confundir D1 com plano-D1 nem K1 com a análise K1 |
| **V1–V6, E1–E17, R1–R4, F1…** | Validadores da v1.1; editores do manual; revisores e editores da revisão final de 06/12 | — | `fontes/V…`, `validacao/MUDANCAS-En.md (arquivo de trabalho, não publicado)` |
| **SPA nnnn / funil nnnn / BizProc nnnn** | Número do kanban, funil ou modelo no Bitrix | — | `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md`; `validacao/bx2/ROBOS/ROBOS (arquivo de trabalho, não publicado)-<SPA>.md` |
| **Siglas de repositório** (PT, CH, GI, SI, LX, ZA, HE, DS, FG, SU, FI, ES, LO, LA, DP, TG, FX, FU, SITE) | Repositório de um cartão ou citação `Repo:arquivo:linha` | — | Anexo do plano §1 |

---

## 5. Estado da execução (conferido com `gh` em 06/12/2026, 23:31 UTC)

> **Mais recente (07/12/2026, 05:15 UTC):** use `anexos/ANDAMENTO-EXECUCAO.md` e a tabela §0.1 de `anexos/PLANO-REPLICACAO-BITRIX.md`; a tabela abaixo é o retrato de 06/12. Mudou desde então: Zapp #3717 (RB-007), Champions #1081 (RB-042) e Loggi #708 (RB-092, migration não aplicada) mescladas; abertas Finance #777, Champions #1083, Fast #577/#578, Design #261, Estoki #703.

Dono aprovou o plano e as DEC-01 a DEC-05 em 06/12/2026 (a DEC-05 aprovou só a cópia da O.S. fechada no Promo Design; o destino da O.S. segue pendente na DD-11). "Mesclada" e o CI foram conferidos com `gh pr view` às 23:31 UTC; aplicação em banco e comportamento só onde está dito. CI muda a cada push: confira de novo antes de agir.

| Repositório · PR | Cartão / decisão | Estado (CI às 23:31 UTC) | Observação |
|---|---|---|---|
| [promo-tarefas #1](https://github.com/adm01-debug/promo-tarefas/pull/1) | RB-001 · DD-88 · DEC-01 | **Mesclada** 06/12 22:39 UTC | Módulo Tarefas do Zapp extraído, banco atrás de um adaptador |
| [promo-tarefas #2](https://github.com/adm01-debug/promo-tarefas/pull/2) | RB-003 | **Mesclada** 06/12 22:49 UTC | Migration-modelo das tarefas e edges `tarefas-inbox` e `tarefas-api` (modelo: cada sistema aplica a sua cópia na PR de adoção) |
| [promo-tarefas #3](https://github.com/adm01-debug/promo-tarefas/pull/3) | RB-004 | **Mesclada** 06/12 22:55 UTC | Kit de eventos: outbox, despachante assinado com retentativa e recebedor sem duplicar |
| [promo-tarefas #4](https://github.com/adm01-debug/promo-tarefas/pull/4) | RB-007 (parte) | **Mesclada** 06/12 22:58 UTC | `vendor-sync --pastas` (cada sistema escolhe as pastas que recebe) |
| [Zapp_Web_V2 #3714](https://github.com/adm01-debug/Zapp_Web_V2/pull/3714) | DD-45 | **Mesclada** 06/12 22:09 UTC e **aplicada** — com o check `Contrato DB offline` vermelho (herdado da main? NÃO VERIFICADO) | Limpeza de 730 dias desligada; prova (0 jobs `lgpd-*`, prazos 36.500, ledger `20261204190000`) registrada em `fontes/BRIEF-V1.3.md` |
| [Zapp_Web_V2 #3702](https://github.com/adm01-debug/Zapp_Web_V2/pull/3702) | — | Mesclada 06/12 17:54 UTC — com `Contrato DB offline` vermelho (herdado? NÃO VERIFICADO) | Consertou a guarda do expurgo (por isso a #3714 era urgente) |
| [Zapp_Web_V2 #3709](https://github.com/adm01-debug/Zapp_Web_V2/pull/3709) | — | Aberta (2 falhas) — **não mesclar com a 058** | Resgata 34 migrations da #3632, entre elas `20261205150000_058_agendar_jobs_lgpd_purge.sql`, que agenda `lgpd-purge-talkx-dados` (texto de campanha) e `lgpd-purge-voice-logs` (comandos de voz): contraria DD-45 e DD-101 (histórico e voz guardados para sempre). Só `lgpd-purge-ai-rate-limit` pode ficar. Alerta nos comentários da PR |
| [Zapp_Web_V2 #3713](https://github.com/adm01-debug/Zapp_Web_V2/pull/3713) | — | Aberta (4 falhas) — **não mesclar com a 058** | Resgata a pilha inteira da #3632 (318 arquivos) e traz a mesma 058; a `20261206235500_lgpd1_desliga_expurgo_730.sql` dela só tira os 3 jobs do LGPD-1. Alerta na PR |
| [Zapp_Web_V2 #3663](https://github.com/adm01-debug/Zapp_Web_V2/pull/3663) | Onda 0 / corte | Aberta (3 falhas, inclusive `CI Gate (required check)`) | Desliga a integração Bitrix24 sem apagar código |
| [Departamento_Pessoal_V3 #1042](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1042) | RN-15 · DD-118 · RB-178 (parte) | **Mesclada** 06/12 22:28 UTC — com `Integridade do banco canônico (live)` vermelho (herdado? NÃO VERIFICADO) | Vale até 30%; parâmetro da empresa só reduz. Falta: aprovação só por papel Financeiro (RB-226), índice único "1 por mês" (RB-227) e o dia (pede no 14, recebe no 15 — DD-102) |
| [Departamento_Pessoal_V3 #1038](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1038) | — | Aberta, **aguarda o dono** (2 falhas) | 42 migrations; bloqueia a faixa do DP |
| [Departamento_Pessoal_V3 #1045](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1045) | RB-005 · DD-89 · DEC-02 | Aberta, **aguarda o dono** (lote DP onda 0; 1 falha `Integridade do banco canônico (live)`) | Depende da #1038 |
| [Departamento_Pessoal_V3 #1051](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1051) | RB-006 · evento 39 | Aberta, **aguarda o dono** (lote DP onda 0; CI rodando, 1 falha `Integridade do banco canônico (live)`) | DP avisa quando colaborador entra, muda ou sai e passa a ser lido sem chave de administrador |
| [Promo_Finance_V2 #772](https://github.com/adm01-debug/Promo_Finance_V2/pull/772) | RB-010/RB-016 (parte) · DD-43 | Aberta, **aguarda o dono** (2 falhas: `Supabase DB Linter`, `Quality Gate & Tests`) | PIX só na chave validada, 24 h, alçada por papel (quem ocupa cada papel: DD-121); as telas que faltam são o RB-228. A tabela `fornecedor_chaves_pix` dela é cópia de leitura; o dono da chave é o Singu (DD-120) |
| [Promo_Finance_V2 #768](https://github.com/adm01-debug/Promo_Finance_V2/pull/768) | — | Aberta (2 falhas) | 7 migrations que só existiam em produção; bloqueia a faixa do Finance |
| [Promo_Finance_V2 #777](https://github.com/adm01-debug/Promo_Finance_V2/pull/777) | RB-009 (com RB-008/RB-024) | Aberta (CI rodando) | Pedido de pagamento do Supply vira conta a pagar por parcela — **continue nela** |
| [Promo_Finance_V2 #776](https://github.com/adm01-debug/Promo_Finance_V2/pull/776) | evento 9 (lado Finance) | Aberta (4 falhas, inclusive `Varredura de segredos (gitleaks)`) | Recebe a venda aprovada do Champions. A #770 (mesma ideia) foi fechada sem merge em 06/12 20:10 UTC |
| [Promo_Supply_V2 #865](https://github.com/adm01-debug/Promo_Supply_V2/pull/865) | RB-008 | Aberta (lote Supply onda 1; CI sem falha) | Supply pede o pagamento ao Finance e deixa de pagar |
| [Promo_Gifts_V4 #4529](https://github.com/adm01-debug/Promo_Gifts_V4/pull/4529) | RB-033 · evento 4 | Aberta (9 ok, 3 rodando) | Orçamento chega ao Champions com itens e vira pedido. Antes de mesclar: segredo `QUOTE_SYNC_API_KEY` igual nos dois e mapa `external_seller_map` (DD-123) |
| [Promo_Gifts_V4 #4523](https://github.com/adm01-debug/Promo_Gifts_V4/pull/4523) | — | **Fechada** 06/12 23:23 UTC (o dono aprovou) | Só trocava a URL; substituída pela #4529. Conteúdo guardado nas tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` (`13cf6a6`) e `arquivo/2026-12-06/pr4523-head-final` (`f1e53cd`) |
| [Promo_Gifts_V4 #4537](https://github.com/adm01-debug/Promo_Gifts_V4/pull/4537) | RB-034 (parte) | Aberta (CI rodando) | Validade da proposta fica em 7 dias em todo o sistema (RN-05) |
| [Promo_Champions_V2.1 #1079](https://github.com/adm01-debug/Promo_Champions_V2.1/pull/1079) | evento 9 (venda → Finance) | Aberta (1 falha `Supabase Types Drift`) | Venda aprovada vai para o Finance |
| [Promo_Champions_V2.1 #1081](https://github.com/adm01-debug/Promo_Champions_V2.1/pull/1081) | RB-042 | Mesclada 07/12 00:17 UTC (deploy Vercel `success`) | Motivo de perda com a lista do dono, obrigatório no pipeline e no Rejeitar |
| [Singu_V2 #557](https://github.com/adm01-debug/Singu_V2/pull/557) | DD-41 | **Mesclada** 06/12 22:25 UTC — com `rls-baseline` vermelho (herdado? NÃO VERIFICADO) | Rodízio: trava sem compras, gira para sempre, teto 100, 20 protegidas, validação da IC |
| [Singu_V2 #561](https://github.com/adm01-debug/Singu_V2/pull/561) | DD-41 · DD-125 | Aberta (1 falha `rls-baseline`) | Teto real por closer (o teto "por semana × por closer" é a DD-125) |
| [Singu_V2 #562](https://github.com/adm01-debug/Singu_V2/pull/562) | DD-41 | Aberta, **aguarda o dono** (migration; 1 falha `rls-baseline`) | Carteira: pesquisa de existência, fila da IC, 20 protegidas, selos e alertas (empilhada na #557) |
| [Singu_V2 #569](https://github.com/adm01-debug/Singu_V2/pull/569) | RB-015 (e parte do RB-014) · DD-120 | Aberta (lote Singu onda 1; CI rodando) | Chave PIX na ficha do fornecedor |

Antes de abrir PR num repositório, liste as abertas: `gh pr list -R adm01-debug/<Repo> --state open`. PR aberta nos mesmos arquivos → pare e avise. As PRs com migration aguardam o dono por lote (DD-122).

**Próximos cartões (ordem do plano):**
- **Onda 0 (fundação):** RB-002 (4 peças que faltam no WorkItem), RB-007 (o que falta depois da `promo-tarefas` #4: o Zapp passar a usar a cópia `vendor`; em 06/12 23:31 UTC havia trabalho em worktree, ainda sem PR — antes de começar, confira com `gh pr list -R adm01-debug/Zapp_Web_V2` e não duplique), RB-218 e RB-222 (motor de robôs e tela "Robôs"). **RB-001, RB-003 e RB-004 já estão mesclados** (`promo-tarefas` #1 a #3); RB-005 e RB-006 têm PR aberta aguardando o dono (DP #1045 e #1051) — não refaça.
- **Onda 1 (dinheiro seguro):** RB-009 **tem PR aberta (Finance #777)** — continue nela; RB-015 tem PR aberta (Singu #569); RB-010 (alçada), RB-011, RB-012 (`pagamento.efetuado` com comprovante), RB-013 (Supply envia o comprovante uma vez pelo Zapp), RB-014 (Singu: fila de saída), RB-016 (`pagar_pix` só na chave validada; parte na #772), RB-228 (telas da trava PIX da #772), RB-017 a RB-026.
- Cartões travados por decisão do dono: DEC-06 a DEC-19 (Parte 10.2.6), DD-11 (destino da O.S.), DD-121 a DD-125 (10.2.11 e 10.3) e a coluna "flag" de cada cartão.

---

## 6. O que NUNCA fazer

| Nunca | Por quê / regra |
|---|---|
| Rodar DDL (inclusive cron, grant, RLS) em produção sem o dono, mesmo "em emergência"; `db reset`, `db push` ou script de escrita contra produção | `~/REGRAS-DOS-AGENTES.md` §7; produção é só leitura para diagnóstico |
| Copiar segredo (chave, token, senha, webhook, `service_role`) para código, commit, PR, manual ou resposta | §8 das regras; a lista de troca é do dono (DD-23) |
| Commitar, rebasear, dar force-push ou mesclar em branch ou PR de outro agente | §6 das regras |
| Consertar Bitrix24, n8n, painéis da VPS ou Apps Script | DD-90; o defeito vira requisito do herdeiro |
| Apagar código "morto", tela não ligada, branch, worktree, pasta ou dado | §5 das regras; termine e ligue. "Apagar" nos planos = desativar, revogar ou arquivar |
| Ligar expurgo, limpeza ou anonimização de histórico de contato ou de voz (inclusive mesclar a migration 058 das Zapp #3709/#3713 com os jobs `lgpd-purge-*`) | DD-45, DD-101; regra do Zapp de 03/11 ("nenhum agente cria job de expurgo") |
| Chamar, testar ou divulgar webhook do n8n ou do Bitrix | Os caminhos de webhook do n8n citados no manual são **nomes legíveis** (ex.: `/webhook/Aprovacao-Peca-Piloto`), **não UUID**, e **não têm autenticação**: quem chama dispara o fluxo (aprovar peça, mandar comprovante, pedir compra). Risco do legado aceito até o corte (DEC-18); o herdeiro usa evento assinado (RB-004) |
| Criar exportação, download ou cópia em massa de dados | DD-07, DD-97 |
| Pôr dado pessoal além de nome e cargo no manual ou em relatório | Briefs V1.1–V1.3 |
| Trabalhar fora de `~/projetos` (ou no clone principal em vez de worktree) | §1 das regras |
| Dar algo como "pronto", "testado" ou "funcionando" sem ter rodado e sem evidência | §3 e §4 das regras |
| Escolher entre duas decisões do dono que se contradizem | Vai para a Parte 10.3 como "CONFLITO NAS DECISÕES DO DONO" |
| Trabalhar no `hermes-promo` ou no `Evolution_Api_Stack` | Ordem do dono (memória de 30/11): só ler e reportar |

---

## 7. Como validar uma afirmação do manual

1. **Ache o código** da afirmação (P, RN, DD, DEC, RB, FA, K, C, N, B, V) e vá ao lugar da tabela do §4.
2. **Código-fonte:** toda citação `Repo/caminho:linha` ou `XX:caminho:linha` (sigla do §4) se confere com `git -C ~/projetos/<Repo> fetch origin && git -C ~/projetos/<Repo> show origin/main:<caminho> | sed -n '<linha>p'`. O manual leu a `origin/main` de 05–06/12/2026; se a linha mudou, procure o trecho com `git grep`.
3. **PR:** `gh pr view <n> -R adm01-debug/<Repo> --json state,mergedAt,statusCheckRollup`.
4. **Banco:** só leitura, e **confira qual projeto respondeu** antes de qualquer SQL (vários MCP de Supabase na mesma sessão). O projeto oficial de cada sistema está no `AGENTS.md` do repositório; o `indice-maquina.json` traz o `project_id` do `supabase/config.toml` de cada um (conferir com o `AGENTS.md`, que vence).
5. **Bitrix:** só métodos de leitura (`*.get`, `*.list`); a tela é a fonte dos robôs (`fontes/bx2/ROBOS/`). **n8n:** só `list`/`get`, nunca executar ou ativar; o fluxo é achado pelo id em `fontes/n8n/N8N-N5.md` §7.
6. **Decisão do dono:** a fonte está na coluna "Fonte e data" da Parte 10. Planos de 25–26/11 = README dos planos no Acervo (linha citada). Mensagens de 06/12 = registradas nos briefs (`fontes/BRIEF-V1.2.md`, `BRIEF-V1.3.md`, `BRIEF-EXECUCAO.md`).
7. **Sem prova** → escreva "NÃO VERIFICADO" com o motivo. Contagem de registros nunca prova que algo "não funciona" (nenhum sistema está em produção).
