#!/usr/bin/env python3
"""Pós-montagem da v1.3: (1) referências a fontes/ que não foram publicadas viram 'validacao/... (arquivo de trabalho, não publicado)';
(2) varredura ampla de segredos em TODO o publicado; sai com erro se achar."""
import os,re,sys
D=os.path.expanduser('~/projetos/_docs/ECOSSISTEMA')
ref=re.compile(r'(?<![\w/.-])fontes/([A-Za-z0-9_./*-]+[A-Za-z0-9_*])')
trocas=0
for root,_,fs in os.walk(D):
    if '/versoes' in root: continue
    for f in fs:
        if not f.endswith(('.md','.json')): continue
        p=os.path.join(root,f); s=open(p,encoding='utf-8',errors='ignore').read()
        def sub(m):
            global trocas
            rel=m.group(1); alvo=os.path.join(D,'fontes',rel)
            if '*' in rel or os.path.exists(alvo) or os.path.isdir(alvo.rstrip('/')): return m.group(0)
            trocas+=1; return f'validacao/{rel} (arquivo de trabalho, não publicado)'
        n=ref.sub(sub,s)
        if n!=s: open(p,'w',encoding='utf-8').write(n)
print('referências a fontes não publicadas ajustadas:',trocas)
# endereços completos de webhook do n8n viram só o nome do caminho (sem host), para o manual não servir de mapa de disparo (R4-13)
wh=re.compile(r'https?://n8n\.atomicabr\.com\.br/(webhook(?:-test)?)/([A-Za-z0-9_./-]+)')
mw=0
for root,_,fs in os.walk(D):
    if '/versoes' in root: continue
    for f in fs:
        if not f.endswith(('.md','.json')): continue
        p=os.path.join(root,f); s2=open(p,encoding='utf-8',errors='ignore').read()
        n,k=wh.subn(lambda m: f'[{m.group(1)} n8n: {m.group(2).split("/")[0]}]', s2)
        if k: mw+=k; open(p,'w',encoding='utf-8').write(n)
print('endereços de webhook n8n reduzidos ao nome:',mw)
PAT=re.compile(r'((?<![A-Za-z])sk-[A-Za-z0-9]{20,}|sbp_[a-f0-9]{20,}|eyJhbGciOi[A-Za-z0-9._-]{30,}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|/rest/[0-9]+/[a-z0-9]{12,}/|\$aact_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|[Bb]earer\s+[A-Za-z0-9._-]{30,}|(?:senha|password|passwd|apikey|api_key|secret)\s*[:=]\s*["\']?[A-Za-z0-9!@#$%^&*._-]{8,})')
achados=[]
for root,_,fs in os.walk(D):
    for f in fs:
        if not f.endswith(('.md','.json','.txt','.tsv')): continue
        p=os.path.join(root,f)
        for i,l in enumerate(open(p,encoding='utf-8',errors='ignore'),1):
            for m in PAT.finditer(l):
                v=m.group(0)
                if re.search(r'\*\*\*|<[^>]+>|\.\.\.|xxx|exemplo|SEU_|\{\{',v,re.I): continue
                achados.append(f'{os.path.relpath(p,D)}:{i}: {v[:14]}…')
print('possíveis segredos:',len(achados)); print('\n'.join(achados[:40]))
sys.exit(1 if achados else 0)
