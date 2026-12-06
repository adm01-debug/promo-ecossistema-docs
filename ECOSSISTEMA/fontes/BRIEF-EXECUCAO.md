# BRIEF — execução dos cartões RB-nnn do plano de replicação (a partir de 06/12/2026)

Dono aprovou o plano e as decisões DEC-01..05 em 06/12/2026 ("todos aprovados!"). Leia antes: `~/REGRAS-DOS-AGENTES.md` (obrigatório), o `AGENTS.md` do repositório, o seu cartão em `~/projetos/_tmp/claude/manual/capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` (linha do RB-nnn: o que fazer, evidências, critério de pronto, dependências) e os anexos que ele citar (`anexo-TAREFAS-KANBAN-CALENDARIO.md`, `anexo-AUTOMACAO-POR-ETAPA.md`, `REGRAS-PAGAMENTO-FORNECEDOR.md`, `anexo-GESTAO-DE-ACESSOS.md` se existir).

## Princípios do dono
- Reaproveitar o melhor código que já existe (nada construído duas vezes). Não consertar legado (Bitrix, n8n, painéis da VPS): o defeito de lá vira critério de pronto aqui.
- Automação máxima com as travas que nunca são puladas (dinheiro, NF, cancelamento, dados de cliente). Operar com poucas pessoas.
- Decisões fixas: DEC-01 repo privado `promo-tarefas` (cópia versionada em `src/vendor/promo-tarefas/` + checagem de hash); DEC-02 DP V3 = fonte única de feriados/horas úteis; DEC-03 Bling com as 3 contas/emitentes; DEC-04 modo fiscal escolhido sempre pelo vendedor (campo obrigatório); DEC-05 O.S. fechada guardada no Promo Design. Alçada: até R$ 5.000 analista financeiro; acima, só coordenadora financeira; sem teto. Comprovante ao fornecedor: Compras (Supply) envia pelo Zapp. Fabricado 50/50 com saldo após triagem aprovada.

## Fluxo obrigatório
1. `gh pr list -R adm01-debug/<Repo> --state open` → PR aberta nos mesmos arquivos = pare e reporte.
2. Worktree: `git -C ~/projetos/<Repo> fetch origin && git -C ~/projetos/<Repo> worktree add ~/projetos/_worktrees/<Repo>/<nome-curto> -b claude/<feat|fix|chore>-<slug>-<AAMMDD-HHMM> origin/main`. Nunca trabalhe no clone.
3. Diff mínimo, um cartão = uma PR. Testes do que tocou + typecheck/lint (comandos do AGENTS.md); só erro seu conta (herdado → registrar com evidência).
4. Migration: na PR, com GRANT + RLS + policy na mesma migration; SECURITY DEFINER com `SET search_path` e checagem de autorização; versão sem colisão (regras do repo). **PR com migration fica ABERTA** com o rótulo/título indicando "lote <sistema> onda <n>" para o dono aprovar por lote. Sem migration/segredo/infra e CI verde → squash-merge e apagar a branch.
5. Commit PT-BR `tipo(escopo): assunto` (commitlint do repo) com linha final `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; push da sua branch; PR com título = o que muda; corpo = cartão RB-nnn + causa + evidência do que foi verificado, terminando com `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
6. Produção só leitura (nada de invocar função/SQL de escrita para "testar"). Segredo novo → listar para o dono, nunca no código.
7. Fim: `git worktree remove` da sua pasta. Resposta final: link(s) da PR, estado/CI, verificado com evidência, depende do dono, NÃO verificado.
