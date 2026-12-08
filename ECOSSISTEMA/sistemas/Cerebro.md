# Dossiê — Cérebro (memória/RAG dos agentes de IA)

> Levantamento somente leitura em 2026-12-06. **Não é sistema de negócio** e não entra no fluxo orçamento→entrega.
> É infraestrutura de memória para os assistentes de IA do dono. Entra no manual só para não ser confundido com um
> sistema operacional.

## 1. Identidade
Três gerações com o mesmo nome:

| Geração | O que é | Status | Evidência |
|---|---|---|---|
| 1. Qdrant "promobrindes_brain" (dez/2025) | Base vetorial no Qdrant Cloud (cluster "promoclaude"), ~18.700 trechos sobre Bitrix24, processos, estoque, integrações, bizproc; embeddings 384-d multilíngues + BM25 | NÃO VERIFICADO se ainda está no ar | `~/Acervo-IA/memorias-claude/Ti01/projects/QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/overview.md` |
| 2. `claude-cerebro` + `claude-cerebro-mcp` + `cerebro-quartz` (mai–set/2026) | Vault Obsidian no GitHub (privado) + Worker Cloudflare MCP com 16 ferramentas (`cerebro_ask`, `cerebro_semantic_search`, `cerebro_search`, `cerebro_get_note`, `cerebro_reindex`…; Vectorize) + site Quartz | repo ativo, último commit 2026-09-26 (`f1952927`) | README de `adm01-debug/claude-cerebro` e `claude-cerebro-mcp` (via `gh api`) |
| 3. "Cérebro" do Hermes | apelido do modelo do agente Hermes (DeepSeek v4) | ver `hermes-promo` | `~/projetos/hermes-promo/README.md` |

Sem clone em `~/projetos`; sem pasta em `40 - SISTEMAS`; sem Supabase próprio.

## 2. Papel
Guardar e buscar o conhecimento da empresa para as IAs: vault com `/10-projetos`, `/20-decisoes` (ADRs),
`/30-sistemas`, `/40-fornecedores` (Stricker/SPOT, XBZ, transportadoras), `/50-clientes` (Sicoob, Sicredi),
`/60-pessoas`, `/70-glossario` (IDs canônicos, CNPJs) (README do `claude-cerebro`, seção "Estrutura").
**Não é responsabilidade dele:** nada do fluxo comercial/operacional. Hoje a função de "memória" está, na prática, com o
**Acervo-IA** (`~/Acervo-IA`, backups classificados de todas as IAs) e com o **graphify** nos repositórios — NÃO
VERIFICADO se o vault ainda é alimentado depois de 2026-09-26.

## 3. Integrações
- Qdrant Cloud (geração 1) — [PARCIAL/legado]; ingestão de documentação do Bitrix24 e processos BPMN.
- **Complemento (C7, v1.5; C7-B-03):** o PROJETO.md da geração 1 nomeia duas iniciativas de IA do dono que o manual não tinha por esse nome: **ARIA** (assistente comercial de IA) e **Customer 360** — provavelmente antecessoras dos agentes do Fator X e do copiloto do Champions; confirmar com o dono se continuam ou foram absorvidas. As contagens do Bitrix citadas ali (147 SPAs, 453 pipelines, 6.144+ campos) são de nov–dez/2025; valem as contagens atuais (Parte 8.5). Fonte: `~/Acervo-IA/projetos-claude/Ti01/QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/PROJETO.md:13-21`.
- GitHub (vault) + Cloudflare Worker/Vectorize (geração 2) — [REAL], endpoint MCP público com chave opcional
  (README do `claude-cerebro-mcp`, seção "Auth (v2)").
- Nenhuma integração com Champions, Gifts, Singu etc.

## 4. Fluxo da empresa
Não participa. Pode servir de **fonte** para o manual (decisões, glossário de IDs, notas de fornecedores/clientes).

## 5. Fontes
- `~/Acervo-IA/sistemas/cerebro/LEIAME.md` e `revisao.md`
- `~/Acervo-IA/memorias-claude/Ti01/projects/QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/overview.md`
- GitHub `adm01-debug/claude-cerebro`, `adm01-debug/claude-cerebro-mcp`, `adm01-debug/cerebro-quartz` (metadados/README)
