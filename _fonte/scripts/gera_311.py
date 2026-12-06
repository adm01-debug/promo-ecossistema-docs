#!/usr/bin/env python3
"""Gera a seção 3.11 do capítulo 03 (v1.3) a partir das extrações em validacao/e13/.
Só leitura dos insumos; escreve validacao/e13/secao-3.11.md."""
import re, os
B = os.path.dirname(os.path.abspath(__file__))
STEPS = [f"P{n:02d}" for n in range(1, 33)] + ["P32b"] + [f"P{n:02d}" for n in range(33, 46)]
TITLES = {
 "P01":"Achar e cadastrar a empresa (ICP)","P02":"Distribuir carteira","P03":"Prospecção ativa","P04":"Lead pelo site",
 "P05":"Atendimento (1º contato)","P06":"Oportunidade","P07":"Montar orçamento","P08":"Layout / mockup","P09":"Revisão do layout",
 "P10":"Proposta pronta","P11":"Envio ao cliente","P12":"Negociação / follow-up","P13":"Decisão do cliente","P14":"Converter em pedido",
 "P15":"Validar cadastro","P16":"Crédito","P17":"Formalizar com o cliente","P18":"Separar itens","P19":"Títulos a receber e data-limite de despacho",
 "P20":"Fechar O.S.","P21":"Solicitação / cotação de compra","P22":"Ordem de compra","P23":"Pagar fornecedor","P24":"Produção no fornecedor",
 "P25":"Liberar coleta","P26":"Escolha do modal","P27":"Coleta e transporte de entrada","P28":"Receber em SP","P29":"Triagem / CQ",
 "P30":"Armazenagem / reserva","P31":"Agendar gravação","P32":"Gravação interna","P32b":"Gravação externa","P33":"Manuseio e embalagem",
 "P34":"Pedido completo / romaneio","P35":"Frete de saída","P36":"Documento fiscal de saída","P37":"Despacho","P38":"Rastreio",
 "P39":"Entrega / comprovante","P40":"NF de venda, boleto e cobrança","P41":"Pagar e conferir frete","P42":"Pós-venda","P43":"Ocorrências / trocas",
 "P44":"Comissão","P45":"Recompra / carteira"}
STEP_RE = re.compile(r"^#{2,3} (P\d\db?)\b")

def sections(fname, only_until=None):
    out = {s: [] for s in STEPS}; cur = None; lineno = {}
    with open(os.path.join(B, fname), encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.rstrip("\n")
            m = STEP_RE.match(line)
            if m:
                cur = m.group(1); lineno.setdefault(cur, i); continue
            if line.startswith("## ") or (line.startswith("# ")):
                cur = None; continue
            if cur and line.startswith("|"):
                out[cur].append(line)
    return out, lineno

def cells(row):
    # divide por | sem quebrar `\|` escapado
    parts = re.split(r"(?<!\\)\|", row.strip())[1:-1]
    return [p.strip() for p in parts]

def is_header(c):
    return all(re.fullmatch(r":?-{3,}:?", x) for x in c) if c else True

def tables(rows):
    """agrupa linhas em tabelas: devolve lista de (header, [rows])"""
    res = []; hdr = None; body = None
    for r in rows:
        c = cells(r)
        if is_header(c):
            continue
        if hdr is None or (body is not None and c and c[0] in ("Sistema · quadro · coluna", "Regra / tarefa criada", "Fluxo n8n (id)", "RB-nnn", "FA-nn") ):
            hdr = c; body = []; res.append((hdr, body)); continue
        body.append(c)
    return res

def cut(t, n):
    t = re.sub(r"\s+", " ", t).strip()
    if len(t) <= n: return t
    t = t[:n]
    if t.count("`") % 2: t = t[:t.rfind("`")]
    if t.count("**") % 2: t = t[:t.rfind("**")]
    return t.rsplit(" ", 1)[0].rstrip(",;:—-") + "…"

def anchor(fname, s, ln):
    return f"`validacao/e13/{fname}` §{s} (linha {ln[s]})" if s in ln else f"`validacao/e13/{fname}` (sem seção {s})"

n8nA, lA = sections("n8n-A.md"); n8nB, lB = sections("n8n-B.md")
rob, lR = sections("bitrix-robos.md"); aut, lT = sections("automacao-tarefas.md")
rb, lP = sections("plano-rb.md"); fa, lF = sections("falhas-fa.md")

out = []
tot = {"n8n":0,"rob":0,"aut":0,"tar":0,"rb":set(),"fa":set()}
for s in STEPS:
    out.append(f"### 3.11.{STEPS.index(s)+1:02d} {s} — {TITLES[s]}\n")
    # n8n
    flows = []; seealso = []
    for fn, src, ln in (("n8n-A.md", n8nA, lA), ("n8n-B.md", n8nB, lB)):
        for hdr, body in tables(src[s]):
            for c in body:
                if len(c) < 7: continue
                if "linha completa em" in c[0] or c[3].startswith("ver P"):
                    nm = re.sub(r"\s*—\s*linha completa em (P\d\db?)", r" → \1", c[0]); seealso.append(nm); continue
                flows.append(c)
    out.append("**Fluxos n8n que executam o passo hoje** (fonte completa: " + anchor("n8n-A.md", s, lA) + "; " + anchor("n8n-B.md", s, lB) + "):\n")
    if flows:
        out.append("| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |\n|---|---|---|---|---|---|---|")
        for c in flows:
            out.append("| " + " | ".join(c[:7]) + " |")
        tot["n8n"] += len(flows)
    else:
        out.append("Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).")
    if seealso:
        out.append("\nTambém tocam o passo (linha completa no passo indicado): " + "; ".join(seealso) + ".")
    out.append("")
    # robôs do Bitrix
    items = []
    for hdr, body in tables(rob[s]):
        for c in body:
            if len(c) < 6 or c[0].lower().startswith("sem robô"): continue
            flag = []
            if c[2] and not re.fullmatch(r"(não|nao)\s*/\s*(não|nao)|—|-", c[2]): flag.append(cut(c[2], 120))
            if c[3] and c[3] not in ("não", "—", "-"): flag.append("desligado: " + cut(c[3], 60))
            if c[4] and c[4] not in ("—", "-", "CONFIRMADA"): flag.append("correção: " + cut(c[4], 140))
            items.append(f"- {cut(c[0], 110)} → {cut(c[1], 170)}" + (" [" + "; ".join(flag) + "]" if flag else "") + f" ({cut(c[5], 60)})")
    out.append(f"**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** ({len(items)} linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: " + anchor("bitrix-robos.md", s, lR) + "):\n")
    out.extend(items or ["- Sem robô na tela para este passo."])
    tot["rob"] += len(items); out.append("")
    # automação alvo e tarefas
    ra = []; rt = []
    for hdr, body in tables(aut[s]):
        h0 = hdr[0] if hdr else ""
        for c in body:
            if len(c) < 4 or c[0].lower().startswith("nada nos anexos"): continue
            if h0.startswith("Regra"):
                rt.append(f"- {cut(c[0], 260)} → **{cut(c[1], 80)}** · {cut(c[2], 60)} · Zapp: {cut(c[3], 90)} ({cut(c[4] if len(c)>4 else '', 70)})")
            else:
                tr = "" if c[2] in ("—", "-", "") else f" · trava: {cut(c[2], 160)}"
                ra.append(f"- {cut(c[0], 90)}: {cut(c[1], 280)}{tr} ({cut(c[3], 70)})")
    out.append(f"**Alvo — robôs por coluna e travas** (`anexo-AUTOMACAO-POR-ETAPA.md`; {len(ra)}; fonte completa: " + anchor("automacao-tarefas.md", s, lT) + "):\n")
    out.extend(ra or ["- Nenhum robô de coluna nos anexos para este passo."]); out.append("")
    out.append(f"**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexo-TAREFAS-KANBAN-CALENDARIO.md`; {len(rt)}):\n")
    out.extend(rt or ["- Nenhuma regra gatilho → tarefa nos anexos para este passo."]); out.append("")
    tot["aut"] += len(ra); tot["tar"] += len(rt)
    # RB
    rbs = []
    for hdr, body in tables(rb[s]):
        for c in body:
            if not c or not c[0].startswith("RB-"): continue
            sysab = ", ".join(re.findall(r"\(([A-Z]{2,4})\)", c[3])) or cut(c[3], 30)
            mig = "migration" if c[4].lower().startswith("sim") else ("migration (deduzido)" if "deduz" in c[4].lower() and "sim" in c[4].lower() else "sem migration")
            rbs.append(f"{c[0]} (onda {c[2]} · {sysab} · {mig}): {cut(c[1], 120)}"); tot["rb"].add(c[0])
    out.append(f"**Cartões do plano de replicação** ({len(rbs)}; fonte completa: " + anchor("plano-rb.md", s, lP) + "):\n")
    out.extend(["- " + x for x in rbs] or ["- Nenhum cartão RB para este passo."]); out.append("")
    # FA
    fas = []
    for hdr, body in tables(fa[s]):
        for c in body:
            if not c or not c[0].startswith("FA-"): continue
            code = c[0].split()[0]; tot["fa"].add(code)
            m = re.search(r"\*\*Neste passo:\*\*\s*(.+?)(?:\s+—\s+|$)", c[2])
            txt = m.group(1) if m else c[2]
            fas.append(f"{code} ({c[1]}): {cut(txt, 200)}")
    out.append(f"**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; {len(fas)}; fonte completa: " + anchor("falhas-fa.md", s, lF) + "):\n")
    out.extend(["- " + x for x in fas] or ["- Nenhum FA."]); out.append("\n")

open(os.path.join(B, "secao-3.11.md"), "w", encoding="utf-8").write("\n".join(out))
print("n8n", tot["n8n"], "robos", tot["rob"], "aut", tot["aut"], "tar", tot["tar"], "RB", len(tot["rb"]), "FA", len(tot["fa"]))
print("bytes", sum(len(x) for x in out))
