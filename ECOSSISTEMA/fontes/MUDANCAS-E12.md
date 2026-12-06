# MUDANCAS-E12 — Robôs de etapa lidos na tela + acessos do Bitrix (06/12/2026)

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
