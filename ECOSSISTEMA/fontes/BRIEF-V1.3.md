# BRIEF — v1.3 do Manual: NADA do que foi descoberto pode ficar fora (06/12/2026)

Ordem do dono (06/12): "seu relatório / auditoria precisa ser exaustivo e minucioso, preparado para leitura de outros agentes de IA — nada que você descobriu ou aprendeu pode ficar fora dele!"

Leia antes: `BRIEF-V1.1.md` e `BRIEF-V1.2.md` (regras de edição, 5 marcas, PT-BR, sem segredo, pessoas só nome+cargo). Fonte editada: `~/projetos/_tmp/claude/manual/capitulos/` — só os arquivos do seu ID.

## Regras para leitura por agentes de IA
- Cada afirmação com **código estável** (P-nn, RN-nn, DD-nn, plano-Dnn, RB-nnn, FA-nn, K-nn, C-nn, N-nn, B-nn) e **evidência** (arquivo:linha no `origin/main` do repo, ou caminho do relatório-fonte em `validacao/`, ou tela/URL do Bitrix, ou id de fluxo n8n). Sem evidência = "NÃO VERIFICADO".
- Cabeçalhos previsíveis; tabelas com colunas fixas; nada de "ver acima" sem link; datas absolutas.
- Ao resumir um relatório-fonte, deixe o link para ele (o relatório também será publicado em `fontes/`).
- Decisões do dono de 06/12 (memória `manual-ecossistema-06-12.md` e os briefs): DD-39 revista, DD-41..DD-48 decididas, DD-88 (tarefas+kanban+calendário+robôs por etapa em todos os sistemas; cada time vê no seu sistema e no Zapp; financeiro = pagar/receber/faturamento no Finance; manuseio time próprio no Fast), DEC-01..05 aprovadas (repo `promo-tarefas`; DP fonte única de feriados; Bling 3 contas; modo fiscal escolhido sempre pelo vendedor; O.S. fechada no Design), "não consertar legado — replicar melhorado", "cards do Bitrix são de teste", "SPAs antiga e 2.0 somam", "alçada Clarkson ≤ R$5.000 / Danila acima, sem teto", "Compras envia o comprovante", "histórico do contato para sempre (limpeza do Zapp desligada e aplicada em 06/12)".

## Insumos que ainda NÃO estão nos capítulos
- `validacao/MUDANCAS-E11.md` seção "PARA OUTROS CAPÍTULOS" (Bitrix → Partes 2,3,4,5,6,7,9,10, 8-B).
- `validacao/MUDANCAS-E12.md` (quando existir: robôs das telas).
- n8n: `validacao/n8n/N8N-N1..N5.md` (305 fluxos lidos nó a nó).
- Conversas com IA: `validacao/conversas/ANALISE-K1..K6.md` + parciais; consolidado em `capitulos/anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-01..56).
- Bitrix pelas telas: `validacao/bx2/ROBOS/*.md`, `bx2/VALIDACAO-TELAS.md`, `bx2/ACESSOS-TELAS.md`.
- Anexos novos: `anexo-TAREFAS-KANBAN-CALENDARIO.md`, `anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-PLANO-REPLICACAO-BITRIX.md` (RB-001..224), `anexo-GESTAO-DE-ACESSOS.md`, `anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md`, `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`.
- Execução já feita em 06/12 (com links): Gifts PR #4529 (orçamento com itens → Champions; aberta, CI); Zapp PR #3714 (limpeza 730 desligada, mergeada e aplicada; prova: 0 jobs lgpd-*, prazos 36500, ledger 20261204190000) e alerta na PR #3709; Finance PR #772 (trava PIX + alçada, aberta p/ dono); `promo-tarefas` criado (PR #1 mergeada); DP V3 vale 30%, feriados RB-005, Supply RB-008 (em andamento — conferir com `gh pr list`).

## Saída
Capítulos editados + `validacao/MUDANCAS-<ID>.md` (o que aplicou, com código de origem; o que não aplicou e por quê). Resposta final: caminho + 5 linhas.
