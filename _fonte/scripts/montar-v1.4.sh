#!/bin/bash
set -e
M=~/projetos/_tmp/claude/manual; C=$M/capitulos; D=~/projetos/_docs/ECOSSISTEMA
fix() { sed -e 's#capitulos/anexo-FICHA-TECNICA-DESIGN-FAST\.md#anexos/FICHA-TECNICA-DESIGN-FAST.md#g' \
            -e 's#capitulos/anexo-FICHAS-POR-TECNICA\.md#anexos/FICHAS-POR-TECNICA.md#g' \
            -e 's#capitulos/anexo-COBERTURA-DAS-FONTES\.md#anexos/COBERTURA-DAS-FONTES.md#g' \
            -e 's#capitulos/anexo-\([A-Z0-9-]*\)\.md#anexos/\1.md#g' -e 's#\banexo-\([A-Z0-9-]*\)\.md#anexos/\1.md#g' -e 's#validacao/#fontes/#g' -e 's#~/projetos/_tmp/claude/manual/fontes/#~/projetos/_tmp/claude/manual/validacao/#g' \
            -e 's#validacao/REGRAS-PAGAMENTO-FORNECEDOR\.md#anexos/REGRAS-PAGAMENTO-FORNECEDOR.md#g' \
            -e 's#~/projetos/_tmp/claude/manual/capitulos/anexos/#anexos/#g' "$1"; }
mkdir -p $D/versoes; [ -f $D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md ] && [ ! -f $D/versoes/MANUAL-v1.3.md ] && cp $D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md $D/versoes/MANUAL-v1.3.md
python3 $M/validacao/e16/gera_indice.py >/dev/null
out=$D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md; : > $out
for f in 00-CAPA-E-VISAO-GERAL 02-FONTES-DA-VERDADE 03-JORNADA-DO-PEDIDO 04-DEPARTAMENTOS 05-COLABORADORES A-CATALOGO-DE-SISTEMAS B-MATRIZ-DE-INTEGRACOES 08-BITRIX24-DE-PARA 08b-N8N-AUTOMACOES 09-ESTADO-REAL-E-PLANO 10-DECISOES-E-GLOSSARIO; do
  fix $C/$f.md | sed -e 's#](\.\./fontes/#](fontes/#g' >> $out; printf '\n\n---\n\n' >> $out; fix $C/$f.md | sed -e 's#](anexos/#](../anexos/#g' -e 's#](sistemas/#](../sistemas/#g' -e 's#](capitulos/#](#g' -e 's#](LEIA-PRIMEIRO-AGENTES-IA\.md#](../LEIA-PRIMEIRO-AGENTES-IA.md#g' -e 's#](fontes/#](../fontes/#g' -e 's#](indice-maquina\.json#](../indice-maquina.json#g' > $D/capitulos/$f.md; done
sed -i '1a\\n> **Nesta cópia separada, os links do sumário levam ao manual único.** Use `../MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` para navegar pelas Partes.\n' $D/capitulos/00-CAPA-E-VISAO-GERAL.md
for a in FICHA-TECNICA-DESIGN-FAST FICHAS-POR-TECNICA COBERTURA-DAS-FONTES ZAPP-CONTEXTO-CHAMPIONS-SINGU BITRIX24-AUTOMACOES-E-KANBANS TAREFAS-KANBAN-CALENDARIO AUTOMACAO-POR-ETAPA PLANO-REPLICACAO-BITRIX GESTAO-DE-ACESSOS FALHAS-E-LACUNAS-DA-ARQUITETURA ANDAMENTO-EXECUCAO; do [ -f $C/anexo-$a.md ] && fix $C/anexo-$a.md | sed -e "s%](anexos/%](%g" > $D/anexos/$a.md; done
fix $M/validacao/REGRAS-PAGAMENTO-FORNECEDOR.md > $D/anexos/REGRAS-PAGAMENTO-FORNECEDOR.md
{ echo '# REGISTRO DE MUDANÇAS — VERSÃO 1.4 (07/12/2026)'; echo; echo 'Versão 1.3 preservada em `versoes/MANUAL-v1.3.md`. Mudanças: (1) anexo novo ANDAMENTO-EXECUCAO.md (estado das PRs em 07/12 05:15 UTC, ordem de aplicação, segredos, EX-01..17, DX-01..05); (2) tabela §0.1 do anexo PLANO-REPLICACAO-BITRIX atualizada (RB-007, RB-042 e RB-092 mesclados; RB-009, RB-043, RB-059, RB-081, RB-092, RB-100 e Fast #578 com PR); (3) nota de atualização na Parte 9.7 e na §5 do guia para agentes; (4) capa com a versão 1.4. O REGISTRO-DE-MUDANCAS-1.3.md não muda.'; } > $D/anexos/REGISTRO-DE-MUDANCAS-1.4.md
for x in LEIA-PRIMEIRO-AGENTES-IA.md indice-maquina.json LEIAME.md; do [ -f $C/$x ] && fix $C/$x > $D/$x; done
bash $M/publicar-fontes.sh
python3 $M/pos-montagem.py
wc -l $out $D/anexos/*.md | tail -14
