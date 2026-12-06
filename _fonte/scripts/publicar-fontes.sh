#!/bin/bash
# Publica os relatórios-fonte (sem dados crus) em _docs/ECOSSISTEMA/fontes/, barrando arquivo com padrão de segredo.
set -e
V=~/projetos/_tmp/claude/manual/validacao; F=~/projetos/_docs/ECOSSISTEMA/fontes; mkdir -p $F
PAT='((^|[^A-Za-z])sk-[A-Za-z0-9_-]{20,}|sbp_[A-Za-z0-9]{20,}|sb_secret_[A-Za-z0-9_-]{10,}|eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|\$aact_[A-Za-z0-9_]{10,}|ptr_[A-Za-z0-9]{20,}|xox[abprs]-[0-9A-Za-z-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|/rest/[0-9]+/[a-z0-9]{10,}|[Bb]earer [A-Za-z0-9._-]{25,}|://[^/ :@]+:[^/ @]{4,}@)'
lista=$( cd $V && ls V[1-6]-*.md COB-*.md BX-B*.md REGRAS-PAGAMENTO-FORNECEDOR.md BRIEF-*.md MUDANCAS-*.md ROTEIRO-BITRIX-ROBOS*.md 2>/dev/null; ls c5-partes/H*.md tecnicas/*.md 2>/dev/null; cd $V && ls conversas/ANALISE-K*.md conversas/k*/*.md e13/automacao-tarefas.md e13/bitrix-robos.md e13/falhas-fa.md e13/n8n-A.md e13/n8n-B.md e13/plano-rb.md e13/novo-9.4.md n8n/N8N-N*.md bx2/ROBOS/*.md bx2/VALIDACAO-TELAS.md bx2/ACESSOS-TELAS.md 2>/dev/null )
ok=0; bar=0; : > $F/BARRADOS.txt
for a in $lista; do
  if grep -qEI "$PAT" "$V/$a"; then echo "$a" >> $F/BARRADOS.txt; bar=$((bar+1)); continue; fi
  mkdir -p "$F/$(dirname $a)"; cp "$V/$a" "$F/$a"; ok=$((ok+1))
done
echo "fontes publicadas: $ok | barradas por padrão de segredo: $bar (ver fontes/BARRADOS.txt)"
