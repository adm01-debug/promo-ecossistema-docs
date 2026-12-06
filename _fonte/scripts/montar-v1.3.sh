#!/bin/bash
set -e
M=~/projetos/_tmp/claude/manual; C=$M/capitulos; D=~/projetos/_docs/ECOSSISTEMA
fix() { sed -e 's#capitulos/anexo-FICHA-TECNICA-DESIGN-FAST\.md#anexos/FICHA-TECNICA-DESIGN-FAST.md#g' \
            -e 's#capitulos/anexo-FICHAS-POR-TECNICA\.md#anexos/FICHAS-POR-TECNICA.md#g' \
            -e 's#capitulos/anexo-COBERTURA-DAS-FONTES\.md#anexos/COBERTURA-DAS-FONTES.md#g' \
            -e 's#capitulos/anexo-\([A-Z0-9-]*\)\.md#anexos/\1.md#g' -e 's#\banexo-\([A-Z0-9-]*\)\.md#anexos/\1.md#g' -e 's#validacao/#fontes/#g' -e 's#~/projetos/_tmp/claude/manual/fontes/#~/projetos/_tmp/claude/manual/validacao/#g' \
            -e 's#validacao/REGRAS-PAGAMENTO-FORNECEDOR\.md#anexos/REGRAS-PAGAMENTO-FORNECEDOR.md#g' \
            -e 's#~/projetos/_tmp/claude/manual/capitulos/anexos/#anexos/#g' "$1"; }
mkdir -p $D/versoes; [ -f $D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md ] && [ ! -f $D/versoes/MANUAL-v1.2.md ] && cp $D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md $D/versoes/MANUAL-v1.2.md
python3 $M/validacao/e16/gera_indice.py >/dev/null
out=$D/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md; : > $out
for f in 00-CAPA-E-VISAO-GERAL 02-FONTES-DA-VERDADE 03-JORNADA-DO-PEDIDO 04-DEPARTAMENTOS 05-COLABORADORES A-CATALOGO-DE-SISTEMAS B-MATRIZ-DE-INTEGRACOES 08-BITRIX24-DE-PARA 08b-N8N-AUTOMACOES 09-ESTADO-REAL-E-PLANO 10-DECISOES-E-GLOSSARIO; do
  fix $C/$f.md | sed -e 's#](\.\./fontes/#](fontes/#g' >> $out; printf '\n\n---\n\n' >> $out; fix $C/$f.md | sed -e 's#](anexos/#](../anexos/#g' -e 's#](sistemas/#](../sistemas/#g' -e 's#](capitulos/#](#g' -e 's#](LEIA-PRIMEIRO-AGENTES-IA\.md#](../LEIA-PRIMEIRO-AGENTES-IA.md#g' -e 's#](fontes/#](../fontes/#g' -e 's#](indice-maquina\.json#](../indice-maquina.json#g' > $D/capitulos/$f.md; done
sed -i '1a\\n> **Nesta cópia separada, os links do sumário levam ao manual único.** Use `../MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` para navegar pelas Partes.\n' $D/capitulos/00-CAPA-E-VISAO-GERAL.md
for a in FICHA-TECNICA-DESIGN-FAST FICHAS-POR-TECNICA COBERTURA-DAS-FONTES ZAPP-CONTEXTO-CHAMPIONS-SINGU BITRIX24-AUTOMACOES-E-KANBANS TAREFAS-KANBAN-CALENDARIO AUTOMACAO-POR-ETAPA PLANO-REPLICACAO-BITRIX GESTAO-DE-ACESSOS FALHAS-E-LACUNAS-DA-ARQUITETURA; do [ -f $C/anexo-$a.md ] && fix $C/anexo-$a.md > $D/anexos/$a.md; done
fix $M/validacao/REGRAS-PAGAMENTO-FORNECEDOR.md > $D/anexos/REGRAS-PAGAMENTO-FORNECEDOR.md
{ echo '# REGISTRO DE MUDANÇAS — VERSÃO 1.3 (06/12/2026)'; echo; echo 'Versão 1.2 preservada em `versoes/MANUAL-v1.2.md`. Origem: estudo exaustivo do Bitrix24 (API + telas: 457 funis, 170 BizProc, robôs, acessos), dos 305 fluxos do n8n, análise das conversas com IA (K1–K6, FA-01..56), desenhos de tarefas/kanban/calendário, automação por etapa e gestão de acessos, plano de replicação (RB-nnn) e execução de 06/12.'; echo;
  for e in E11 E12 E13 E14 E15 E16 E17 F1 F2 F3 F4; do [ -f $M/validacao/MUDANCAS-$e.md ] && { echo; echo "---"; echo; sed 's/^# /## /' $M/validacao/MUDANCAS-$e.md; }; done; } > $D/anexos/REGISTRO-DE-MUDANCAS-1.3.md
for x in LEIA-PRIMEIRO-AGENTES-IA.md indice-maquina.json LEIAME.md; do [ -f $C/$x ] && fix $C/$x > $D/$x; done
bash $M/publicar-fontes.sh
python3 $M/pos-montagem.py
wc -l $out $D/anexos/*.md | tail -14
