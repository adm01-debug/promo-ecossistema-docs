#!/usr/bin/env python3
"""Gera capitulos/indice-maquina.json a partir das tabelas do manual (E16, v1.3, 06/12/2026).
Só lê arquivos do manual e `git show origin/main:supabase/config.toml` dos clones (ref do projeto, sem chaves)."""
import json, re, subprocess, os, datetime
# Caminhos: no repositório adm01-debug/promo-ecossistema-docs o script fica em _fonte/scripts/ e lê _fonte/capitulos/;
# na pasta de trabalho, lê ~/projetos/_tmp/claude/manual/capitulos. Variáveis MANUAL_CAPITULOS, MANUAL_VALIDACAO e MANUAL_PUBLICADO mandam.
_aqui=os.path.dirname(os.path.abspath(__file__))
M=os.path.expanduser('~/projetos/_tmp/claude/manual'); P=os.path.expanduser('~/projetos')
C=os.environ.get('MANUAL_CAPITULOS') or (os.path.normpath(_aqui+'/../capitulos') if os.path.isdir(_aqui+'/../capitulos') else M+'/capitulos')
V=os.environ.get('MANUAL_VALIDACAO') or M+'/validacao'
D=os.environ.get('MANUAL_PUBLICADO') or os.path.expanduser('~/projetos/_docs/ECOSSISTEMA')
def rd(f): return open(f,encoding='utf-8').read().split('\n')
def cells(line):
    t=line.strip()
    if not t.startswith('|'): return None
    return [c.strip() for c in t.strip('|').split('|')]
def clean(t): return re.sub(r'\s+',' ',re.sub(r'\*\*|`|\[([^\]]+)\]\([^)]+\)',lambda m:m.group(1) or '',t)).strip()
DATE=re.compile(r'\b(\d{2})/(\d{2})/(\d{4})\b')
def firstdate(t):
    ds=sorted(f"{y}-{mo}-{d}" for d,mo,y in DATE.findall(t)); return ds[-1] if ds else None
def tables(lines):
    """yield (secao_atual, header, row) para cada linha de tabela"""
    sec=''; hdr=None
    for ln in lines:
        if ln.startswith('#'): sec=ln.lstrip('#').strip(); hdr=None; continue
        c=cells(ln)
        if c is None: hdr=None; continue
        if all(re.fullmatch(r':?-+:?',x) for x in c if x): continue
        if hdr is None: hdr=c; continue
        yield sec,hdr,c
def col(hdr,row,*names):
    for n in names:
        for i,h in enumerate(hdr):
            if clean(h).lower().startswith(n.lower()) and i<len(row): return row[i]
    return ''

# ---------- sistemas (00-CAPA §1.3) ----------
REPO={'Promo Champions V2.1':'Promo_Champions_V2.1','Promo Gifts V4':'Promo_Gifts_V4','SINGU V2':'Singu_V2','Departamento Pessoal V3':'Departamento_Pessoal_V3',
 'Fator X V2':'Fator_X_V2','Zapp Web V2':'Zapp_Web_V2','Hello V3':'Hello_V3','Fuxico V2':'Fuxico_V2','Promo Lux V2':'Promo_Lux_V2','Sales Machine V1':'Sales_Machine_V1',
 'Promo Design V2':'Promo_Design_V2','Promo Finance V2':'Promo_Finance_V2','Promo Supply V2':'Promo_Supply_V2','Loggi Flow V2':'Loggi_Flow_V2','Lalamove V2':'Lalamove_V2',
 'Estoki V2':'Estoki_V2','Fast Gravações V2':'Fast_Gravacoes_V2','Task Gifts V2':'Task_Gifts_V2','Visão V2':'Visao_V2','Sentinela V2':'Sentinela_V2','Match':'Match','Multiplixe V2':'Multiplixe_V2','Promo Brindes V1':'Promo_Brindes_V1','Promo Brindes Premium V1':'Promo_Brindes_Premium_V1','Brindes Sicoob V2':'Brindes_Sicoob_V2'}
DONO={'Promo Champions V2.1':['pedido','comissão','metas e ranking de vendas'],'Promo Gifts V4':['produtos','personalização (técnicas, locais, cores, preços de gravação)','orçamento','ficha técnica produto × técnica (DD-37)'],
 'SINGU V2':['clientes','fornecedores','transportadoras','contatos e telefones','carteira','histórico de interações (DD-45)','chave PIX do fornecedor (DD-43)','marca do cliente (DD-38)'],
 'Departamento Pessoal V3':['colaboradores','cargos','departamentos','feriados e horas úteis (DD-89)','acessos (plano-D36)'],'Fator X V2':['agentes de IA'],
 'Zapp Web V2':['comunicação WhatsApp e chat interno','SMS (recomendação DD-75)'],'Hello V3':['ligações de voz'],'Fuxico V2':['leitura do Gmail'],'Promo Finance V2':['títulos a pagar e a receber','NF','crédito','empresas do grupo (DD-17)','patrimônio e suprimentos internos (RN-32)'],
 'Promo Supply V2':['pedido de compra','ordem de compra'],'Promo Design V2':['mockup e arte','O.S. fechada (DD-37)'],'Estoki V2':['estoque','recebimento','triagem','box de saída (DEC-10, pendente)'],
 'Fast Gravações V2':['produção e gravação','primeira peça (DD-39)','manuseio','biblioteca de tintas e máquinas (DD-37)'],'Loggi Flow V2':['frete e cotação','dados de API da transportadora (DD-36)'],'Lalamove V2':['corridas urbanas']}
PROJ_AGENTS={'Promo_Brindes_V1':('xlzmclcjdncjfdrjxclt','AGENTS.md do repo (Supabase isolado do site; o catálogo é lido do Gifts, só leitura)'),
 'Promo_Brindes_Premium_V1':('whwloseshzraipljisqo','AGENTS.md do repo (banco dedicado à vitrine; o catálogo é lido do Gifts, só leitura)')}
def projeto(repo):
    try:
        out=subprocess.run(['git','-C',f'{P}/{repo}','show','origin/main:supabase/config.toml'],capture_output=True,text=True,timeout=30).stdout
        m=re.search(r'^project_id\s*=\s*"?([a-z]{20})"?',out,re.M); return m.group(1) if m else None
    except Exception: return None
sistemas=[]
for sec,h,r in tables(rd(C+'/00-CAPA-E-VISAO-GERAL.md')):
    if not sec.startswith('1.3'): continue
    nome=clean(col(h,r,'Sistema')).rstrip(' *').strip('\\').strip()
    nome=re.sub(r'\s*\\\*$','',nome)
    if len(nome)>60 and not all(x.strip() in REPO for x in nome.split('·')):
        if clean(col(h,r,'Camada'))=='Fora do fluxo do pedido': continue  # cada um vira entrada própria pelo dossiê (abaixo)
        grupo={'Em uso hoje, a substituir':'Painéis da VPS (legado, a substituir)','Fora do fluxo do pedido':'Sistemas fora do fluxo do pedido','Sem ficha neste manual':'Sistemas sem ficha neste manual'}
        sistemas.append({'nome':grupo.get(clean(col(h,r,'Camada')),'grupo'),'camada':clean(col(h,r,'Camada')),'repo':None,'projeto_supabase':None,'projeto_fonte':None,
          'itens':nome,'papel':clean(col(h,r,'Papel')),'departamento':clean(col(h,r,'Departamento')),'dono_de':[]}); continue
    for n in [x.strip() for x in nome.split('·')]:
        repo=REPO.get(n); pj=projeto(repo) if repo and os.path.isdir(f'{P}/{repo}') else None
        pf='supabase/config.toml em origin/main (conferir no AGENTS.md do repo, que vence)' if repo else None
        if repo in PROJ_AGENTS and not pj: pj,pf=PROJ_AGENTS[repo]
        sistemas.append({'nome':n,'camada':clean(col(h,r,'Camada')),'repo':f'adm01-debug/{repo}' if repo else None,
          'projeto_supabase':pj,'projeto_fonte':pf,'dossie':f'sistemas/{repo}.md' if repo and os.path.exists(f'{D}/sistemas/{repo}.md') else None,
          'papel':clean(col(h,r,'Papel')),'departamento':clean(col(h,r,'Departamento')),'dono_de':DONO.get(n,[])})
# um sistema por dossiê publicado que ainda não tem entrada
_com=set((x.get('dossie') or '') for x in sistemas)
for f in sorted(os.listdir(D+'/sistemas')) if os.path.isdir(D+'/sistemas') else []:
    if not f.endswith('.md') or 'sistemas/'+f in _com: continue
    linhas=open(f'{D}/sistemas/{f}',encoding='utf-8').read().split('\n')
    tit=clean(re.sub(r'^#+\s*(Dossiê\s*—\s*)?','',linhas[0]))
    resumo=next((clean(l.lstrip('> ')) for l in linhas[1:15] if l.startswith('>') and 'somente leitura' not in l.lower() and 'Etiquetas' not in l and 'Legenda' not in l),'')
    stem=f[:-3]; pj=projeto(stem) if os.path.isdir(f'{P}/{stem}') else None
    sistemas.append({'nome':tit,'camada':'Fora do fluxo do pedido (ficha só no dossiê)','repo':f'adm01-debug/{stem}' if os.path.isdir(f'{P}/{stem}') else None,
      'projeto_supabase':pj,'projeto_fonte':'supabase/config.toml em origin/main (conferir no AGENTS.md do repo, que vence)' if pj else None,'dossie':'sistemas/'+f,
      'papel':resumo[:300] or 'Ver o dossiê e a Parte 6','departamento':'—','dono_de':[]})
sistemas.append({'nome':'promo-tarefas','camada':'Componente compartilhado','repo':'adm01-debug/promo-tarefas','projeto_supabase':None,'projeto_fonte':'sem banco próprio (adaptador para o banco de cada sistema)',
  'papel':'Módulo único de tarefas, kanban, calendário e motor de robôs, copiado por versão para cada sistema (DD-88, DEC-01)','departamento':'TI','dono_de':['código do componente de tarefas e robôs']})

# ---------- decisões (Parte 10 + DEC do plano) ----------
decisoes=[]
for sec,h,r in tables(rd(C+'/10-DECISOES-E-GLOSSARIO.md')):
    m=re.match(r'^\**(DD-\d+)\**',clean(r[0]).replace('**',''))
    if not m: continue
    cod=m.group(1); first=clean(r[0])
    if sec.startswith('10.1') or sec.startswith('10.3.1'): st='decidida'
    elif '✅' in r[0] and ('DECIDID' in first or 'RESOLVID' in first) and 'pendente' not in first.lower(): st='decidida'
    elif '✅' in r[0]: st='decidida_em_parte'
    elif sec.startswith('10.3'): st='conflito_pendente'
    else: st='pendente'
    titulo=clean(r[1]); titulo=titulo[:220]+('…' if len(titulo)>220 else '')
    fonte=clean(r[-1]); 
    dt=firstdate(fonte) or firstdate(' '.join(r))
    d={'codigo':cod,'titulo':titulo,'status':st,'data':dt,'data_regra':'data mais recente citada na linha','secao':'Parte '+sec.split(' ')[0],
      'fonte':fonte[:300]+('…' if len(fonte)>300 else '')}
    if not dt: d['data_motivo']='sem data na fonte'
    if sec.startswith('10.2.11'): d['tipo']='acao_do_dono'
    decisoes.append(d)
for sec,h,r in tables(rd(C+'/anexo-PLANO-REPLICACAO-BITRIX.md')):
    md=re.match(r'(DEC-\d{2})\b',clean(r[0]))
    if not md: continue
    n=int(md.group(1)[4:])
    decisoes.append({'codigo':md.group(1),'titulo':clean(col(h,r,'Decisão'))[:220],'status':'decidida' if n<=5 else 'pendente','data':'2026-12-06',
      'secao':'Parte 10.1/10.3' if n<=5 else 'Parte 10.2.6','recomendacao':clean(col(h,r,'Recomendação')),
      'cartoes':['RB-%03d'%int(x) for x in re.findall(r'(?:RB-)?\b(\d{3})\b',clean(col(h,r,'Cartões')))],
      'fonte':'anexos/PLANO-REPLICACAO-BITRIX.md §4'+('; aprovada pelo dono em 06/12/2026 (registro: BRIEF-EXECUCAO.md)' if n<=5 else '')})
    if n==5:  # o dono aprovou só a cópia da O.S. no Design; o destino é a DD-11 (pendente)
        decisoes[-1].update({'titulo':'Cópia da O.S. fechada guardada no Promo Design (aprovada). O destino da O.S. (interna → Fast; externa e fabricado → Supply) NÃO foi decidido: é a DD-11, pendente',
          'nota':'Os cartões RB-068 e RB-076 seguem travados pela DD-11'})

# ---------- cartões RB ----------
cartoes=[]; onda=None
for ln in rd(C+'/anexo-PLANO-REPLICACAO-BITRIX.md'):
    if ln.startswith('### Onda '): onda=int(re.match(r'### Onda (\d)',ln).group(1))
    elif ln.startswith('### Cartões de prova') or ln.startswith('### Cartões do corte'): onda=8
    elif ln.startswith('### Motor de robôs'): onda=0
plan=rd(C+'/anexo-PLANO-REPLICACAO-BITRIX.md'); onda=None; sec=''; hdr=None
for ln in plan:
    if ln.startswith('#'):
        if ln.startswith('### Onda '): onda=int(re.match(r'### Onda (\d)',ln).group(1))
        elif ln.startswith('### Cartões de prova') or ln.startswith('### Cartões do corte'): onda=8
        elif ln.startswith('### Motor de robôs'): onda=0
        hdr=None; continue
    c=cells(ln)
    if c is None: hdr=None; continue
    if all(re.fullmatch(r':?-+:?',x) for x in c if x): continue
    if hdr is None: hdr=c; continue
    if not re.fullmatch(r'RB-\d{3}',clean(c[0])) or clean(hdr[0])!='ID': continue
    dono=clean(col(hdr,c,'Dono')); dep=clean(col(hdr,c,'Depende'))
    flags=[f for f in ['DDL','SEG','$'] if re.search(r'(^|[\s·])'+re.escape(f)+r'($|[\s·(])',dono)]+re.findall(r'DEC-\d{2}',dono)
    cartoes.append({'id':clean(c[0]),'repo_sigla':clean(c[1]),'tamanho':clean(c[2]),'onda':onda,
      'o_que':clean(c[3])[:200]+('…' if len(clean(c[3]))>200 else ''),
      'chama_o_dono':bool(flags),'flags_dono':flags,'depende':sorted(set(re.findall(r'RB-\d{3}',dep))),'depende_texto':dep[:200]})
# estado/PR por cartão (tabela do LEIA-PRIMEIRO §5)
pr_por_rb={}
_sec=''
for sec,h,r in tables(rd(C+'/LEIA-PRIMEIRO-AGENTES-IA.md')):
    if not sec.startswith('5.') or len(r)<3: continue
    m=re.search(r'\[([^\]]+)\]\((https://github\.com/[^)]+)\)',r[0])
    if not m: continue
    est=clean(r[2]).lower(); estado='mesclada' if est.startswith('mesclada') else 'fechada' if est.startswith('fechada') else 'aberta'
    txt=clean(r[1]); antes=txt.split('(')[0]; parte_geral=bool(re.match(r'\s*\(parte\)',txt[len(antes):]))
    for x in re.findall(r'RB-\d{3}',txt):
        parcial=(x not in antes) or parte_geral
        pr_por_rb.setdefault(x,[]).append({'pr':clean(m.group(1)),'url':m.group(2),'estado':estado,'parcial':parcial})
# também a tabela "Estado da execução" do anexo do plano (§0.1): Cartão | Repositório · PR | Estado | O que entrega
for sec,h,r in tables(rd(C+'/anexo-PLANO-REPLICACAO-BITRIX.md')):
    if not sec.startswith('0.1') or len(r)<3 or 'RB-' not in r[0]: continue
    est=clean(r[2]).lower(); estado='mesclada' if ('mesclada' in est or est.startswith('feito')) else 'fechada' if 'fechada' in est else 'aberta' if 'aberta' in est else 'em_execucao' if 'execução' in est else None
    if estado is None: continue
    c0=clean(r[0]); princ=c0.split('(')[0]
    links=list(re.finditer(r'\[([^\]]+)\]\((https://github\.com/[^)]+/pull/\d+)\)',r[1]))[:1]
    for rid in re.findall(r'RB-\d{3}',c0):
        lst=pr_por_rb.setdefault(rid,[]); parcial=(rid not in princ) or ('apoio' in c0) or ('+' in c0 and rid in c0.split('+',1)[1])
        if links:
            u=links[0].group(2)
            if not any(p.get('url')==u for p in lst):
                lst.append({'pr':re.sub(r'\s*\[#',' #',clean(r[1]).split('·')[0].split(' — ')[0]).strip()[:60],'url':u,'estado':estado,'parcial':parcial})
        elif estado=='em_execucao':
            lst.append({'pr':None,'url':None,'estado':'em_execucao','parcial':False,'nota':clean(r[1])[:200]})
for c in cartoes:
    prs=pr_por_rb.get(c['id'],[])
    c['prs']=prs
    c['estado']=('mesclado' if any(p['estado']=='mesclada' and not p['parcial'] for p in prs) else
                 'mesclado_em_parte' if any(p['estado']=='mesclada' for p in prs) else
                 'pr_aberta' if any(p['estado']=='aberta' for p in prs) else
                 'em_execucao_sem_pr' if any(p['estado']=='em_execucao' for p in prs) else 'a_fazer')
# ---------- travas (anexo de automação §2) ----------
GRUPO_TRAVA={'T':'mover para pagar (Contas a Pagar)','D':'dinheiro','F':'NF','C':'cancelamento','K':'cadastro, dados de cliente e mensagens','O':'operação física'}
travas=[]; vistos=set()
aut=rd(C+'/anexo-AUTOMACAO-POR-ETAPA.md')
for ln in aut:
    m=re.match(r'\s*[├└]─\s*(T\d+)\s+(.*)',ln)
    if m and m.group(1) not in vistos:
        vistos.add(m.group(1)); travas.append({'id':m.group(1),'grupo':'T','grupo_nome':GRUPO_TRAVA['T'],'texto':clean(re.split(r'\s{3,}',m.group(2))[0])[:200]})
for sec,h,r in tables(aut):
    if not sec.startswith('2.3'): continue
    cod=clean(r[0])
    if re.fullmatch(r'[DFCKO]\d+',cod) and cod not in vistos:
        vistos.add(cod); travas.append({'id':cod,'grupo':cod[0],'grupo_nome':GRUPO_TRAVA[cod[0]],'texto':clean(r[1])[:200],'fonte':clean(r[-1])[:120]})
estado_trava={}
for sec,h,r in tables(aut):
    if not sec.startswith('2.4'): continue
    marca=re.findall(r'\[(CONSTRUÍDO, SEM TESTE|CONSTRUÍDO|PARCIAL|A CONSTRUIR|DEFEITO)\]',r[1])
    cods=re.findall(r'\b([TDFCKO])(\d+)(?:–[TDFCKO]?(\d+))?',clean(r[0]))
    for g,a,b in cods:
        for k in range(int(a),int(b or a)+1): estado_trava.setdefault(f'{g}{k}',marca[0] if marca else clean(r[1])[:40])
for t in travas: t['estado_06_12']=estado_trava.get(t['id'])
def faixas(lista):
    out={}
    for t in lista: out.setdefault(t['grupo'],[]).append(int(t['id'][1:]))
    return {g:f'{g}{min(v)}–{g}{max(v)}' for g,v in out.items()}
# ---------- falhas FA ----------
falhas=[]; grupo=None
for sec,h,r in tables(rd(C+'/anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md')):
    if not re.fullmatch(r'FA-\d{2}',clean(r[0])): continue
    g=re.match(r'\(([A-I])\)\s*(.*)',sec)
    tit=re.match(r'\*\*(.+?)\*\*',r[2]); 
    falhas.append({'id':clean(r[0]),'gravidade':clean(r[1]).split(' (')[0],'gravidade_texto':clean(r[1]),'grupo':g.group(1) if g else None,'grupo_nome':g.group(2) if g else sec,
      'titulo':clean(tit.group(1)) if tit else clean(r[2])[:160],'quem':clean(r[-1])})
# ---------- eventos (Parte 7 §3) ----------
eventos=[]
for sec,h,r in tables(rd(C+'/B-MATRIZ-DE-INTEGRACOES.md')):
    if not sec.startswith('3.') or not re.fullmatch(r'\d+',clean(r[0])): continue
    marca=re.findall(r'\[(CONSTRUÍDO, SEM TESTE|CONSTRUÍDO|PARCIAL|A CONSTRUIR|DEFEITO)\]',r[4])
    eventos.append({'numero':int(clean(r[0])),'nome':re.findall(r'`([^`]+)`',r[1]) or [clean(r[1])],'descricao':clean(r[1])[:200],
      'origem':clean(r[2]),'destinos':clean(r[3]),'marca':marca[0] if marca else clean(r[4])[:60]})
# ---------- arquivos publicados ----------
DESC={'00-CAPA-E-VISAO-GERAL':'Capa, versão, legenda, Parte 1','02-FONTES-DA-VERDADE':'Parte 2: dono de cada dado','03-JORNADA-DO-PEDIDO':'Parte 3: passos P01–P45 e P32b',
 '04-DEPARTAMENTOS':'Parte 4: departamentos','05-COLABORADORES':'Parte 5: cargos e régua de prazos','A-CATALOGO-DE-SISTEMAS':'Parte 6: ficha de cada sistema',
 'B-MATRIZ-DE-INTEGRACOES':'Parte 7: integrações e malha de 47 eventos','C-PAPEIS-E-FRONTEIRAS':'Parte 6-C: papel e fronteiras de cada sistema; fronteiras medidas em banco e em código','08-BITRIX24-DE-PARA':'Parte 8: Bitrix e herdeiros','08b-N8N-AUTOMACOES':'Parte 8-B: fluxos do n8n',
 '09-ESTADO-REAL-E-PLANO':'Parte 9: estado real e ondas','10-DECISOES-E-GLOSSARIO':'Parte 10: decisões do dono e glossário'}
ANX={'PLANO-REPLICACAO-BITRIX':'228 cartões RB, ondas 0–8, corte, DEC-01..19','TAREFAS-KANBAN-CALENDARIO':'DD-88: componente promo-tarefas e regras gatilho → tarefa nº 1–31','AUTOMACAO-POR-ETAPA':'Motor de robôs, travas e catálogo de 122 robôs',
 'GESTAO-DE-ACESSOS':'Acessos estilo Bitrix melhorado','FALHAS-E-LACUNAS-DA-ARQUITETURA':'FA e ações do dono','BITRIX24-AUTOMACOES-E-KANBANS':'Inventário do Bitrix e mapa de herança',
 'ZAPP-CONTEXTO-CHAMPIONS-SINGU':'DD-47 e Z-D1..10','COBERTURA-DAS-FONTES':'O que foi lido e o que ficou de fora','teste-dialeto-eventos/LEIAME':'Teste executável: os dois dialetos de assinatura de evento se recusam','FICHA-TECNICA-DESIGN-FAST':'Ficha produto × técnica','FICHAS-POR-TECNICA':'Técnicas de gravação',
 'REGRAS-PAGAMENTO-FORNECEDOR':'DD-43 por extenso','AUDITORIA-DUPLICACAO-DADOS':'Duplicação tabela a tabela','BITRIX24-LINHA-DO-TEMPO':'Histórico do desenho no Bitrix','ORGANOGRAMA':'Organograma',
 'REGISTRO-DE-MUDANCAS-1.1':'Mudanças 1.0→1.1','REGISTRO-DE-MUDANCAS-1.2':'Mudanças 1.1→1.2','REGISTRO-DE-MUDANCAS-1.3':'Mudanças 1.2→1.3','REGISTRO-DE-MUDANCAS-1.4':'Mudanças 1.3→1.4','ANDAMENTO-EXECUCAO':'Andamento da execução do plano (07/12/2026)'}
arquivos=[{'caminho':'MANUAL-ECOSSISTEMA-PROMO-BRINDES.md','tipo':'manual','descricao':'Todos os capítulos num arquivo'},
 {'caminho':'LEIA-PRIMEIRO-AGENTES-IA.md','tipo':'guia','descricao':'Guia para agentes de IA'},{'caminho':'indice-maquina.json','tipo':'indice','descricao':'Este índice'}]
arquivos+=[{'caminho':f'capitulos/{k}.md','tipo':'capitulo','descricao':v} for k,v in DESC.items()]
arquivos+=[{'caminho':f'anexos/{k}.md','tipo':'anexo','descricao':v} for k,v in ANX.items()]
if os.path.exists(D+'/LEIAME.md'): arquivos.append({'caminho':'LEIAME.md','tipo':'guia','descricao':'Leia-me da pasta publicada'})
for sub,tipo,desc in [('sistemas','dossie','Dossiê técnico do sistema '),('versoes','versao','Versão anterior do manual ')]:
    if os.path.isdir(f'{D}/{sub}'):
        for f in sorted(os.listdir(f'{D}/{sub}')): arquivos.append({'caminho':f'{sub}/{f}','tipo':tipo,'descricao':desc+f.rsplit('.',1)[0]})
import glob
def g(pad): return sorted(os.path.relpath(x,V) for x in glob.glob(V+'/'+pad))
# mesma lista do publicar-fontes.sh (só relatórios; dado cru, scripts, c5-partes e bx2/B1 não são publicados)
pub=[]
for pad in ['V[1-6]-*.md','COB-*.md','BX-B*.md','REGRAS-PAGAMENTO-FORNECEDOR.md','BRIEF-*.md','MUDANCAS-*.md','ROTEIRO-BITRIX-ROBOS*.md',
            'conversas/ANALISE-K*.md','conversas/k*/*.md','n8n/N8N-N*.md','bx2/ROBOS/*.md','bx2/VALIDACAO-TELAS.md','bx2/ACESSOS-TELAS.md']: pub+=g(pad)
pub+=[x for x in ['e13/automacao-tarefas.md','e13/bitrix-robos.md','e13/falhas-fa.md','e13/n8n-A.md','e13/n8n-B.md','e13/plano-rb.md','e13/novo-9.4.md'] if os.path.exists(f'{V}/{x}')]
barrados=set(open(D+'/fontes/BARRADOS.txt').read().split()) if os.path.exists(D+'/fontes/BARRADOS.txt') else set()
DF=[(r'^V1-COMERCIAL-frag','Fragmento da V1'),(r'^V[1-6]-','Validação da v1.1'),(r'^COB-C6-parte','Cobertura C6, parte'),(r'^COB-','Cobertura v1.2'),(r'^BX-B1-anexo','Bitrix: 2.366 campos'),
    (r'^BX-B1','Bitrix pela API: inventário e herança'),(r'^BX-B2','Bitrix: 170 BizProc'),(r'^BX-B3','Bitrix: tarefas, telefonia, webhooks'),(r'^REGRAS-PAG','Regras de pagamento (DD-43)'),
    (r'^BRIEF-','Brief de edição/execução'),(r'^MUDANCAS-E','Registro do editor'),(r'^MUDANCAS-F','Registro do editor da revisão final'),(r'^MUDANCAS-','Registro de editor'),(r'^ROTEIRO','Roteiro da leitura de telas do Bitrix'),
    (r'^conversas/ANALISE','Análise de conversas com IA'),(r'^conversas/k','Parte de uma análise de conversas'),(r'^n8n/','Estudo do n8n nó a nó'),(r'^bx2/ROBOS/ROBOS-RESUMO','Robôs de todos os funis: resumo'),
    (r'^bx2/ROBOS/','Robôs do Bitrix por entidade'),(r'^bx2/VALIDACAO','Bitrix pelas telas: afirmações conferidas'),(r'^bx2/ACESSOS','Bitrix pelas telas: permissões'),(r'^e13/','Rascunho de trabalho do editor E13')]
for rel in sorted(set(pub)-barrados):
    arquivos.append({'caminho':'fontes/'+rel,'tipo':'fonte','descricao':next((d for p,d in DF if re.search(p,rel)),'Relatório-fonte')})
arquivos.append({'caminho':'fontes/BARRADOS.txt','tipo':'fonte','descricao':'Relatórios-fonte barrados pela varredura de segredo (vazio = nenhum)'})
idx={'versao_manual':'1.4','gerado_em':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
 'gerado_por':'_fonte/scripts/gera_indice.py do repositório privado adm01-debug/promo-ecossistema-docs (E16; revisado por F3 em 06/12/2026), lendo as tabelas de 00-CAPA §1.3, 10-DECISOES, anexo-PLANO-REPLICACAO-BITRIX, anexo-FALHAS-E-LACUNAS, anexo-AUTOMACAO-POR-ETAPA §2, B-MATRIZ §3, LEIA-PRIMEIRO §5 e a regra de publicação do publicar-fontes.sh',
 'aviso':'Índice derivado; em divergência vale o capítulo. Sem segredos: projeto_supabase é só o identificador público do projeto.',
 'contagens':{},'faixas_de_travas':faixas(travas),'sistemas':sistemas,'decisoes':decisoes,'cartoes':cartoes,'falhas':falhas,'eventos':eventos,'travas':travas,'arquivos':arquivos}
idx['contagens']={k:len(idx[k]) for k in ['sistemas','decisoes','cartoes','falhas','eventos','travas','arquivos']}
json.dump(idx,open(C+'/indice-maquina.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(idx['contagens'])
