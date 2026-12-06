# Dossiê — `40 - SISTEMAS\_Ideias de Novos Sistemas`

> Levantamento somente leitura em 2026-12-06.

## 1. Identidade
- Pasta do servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\_Ideias de Novos Sistemas\`.
- Conteúdo inteiro (listagem recursiva): uma subpasta `Sistemas 2027\` com **um arquivo** `Sistemas - 2027.xlsx`
  (10 KB, alterado em 2026-08-03). Nada mais.
- Não é sistema; é uma lista de ideias. Sem repositório, sem Supabase, sem usuário.

## 2. Conteúdo (planilha "Planilha1", 3 linhas)
| Sistema | GitHub | Função (texto da planilha) |
|---|---|---|
| https://omniroute.online/ | github.com/diegosouzapw/OmniRoute | "Gestão e Economia de Tokens - Roteando a tarefa para várias LLms" |
| https://graphify.com/ | github.com/Graphify-Labs/graphify | "Memória de Contexto" |

Fonte: cópia em `~/projetos/_tmp/claude/manual/ps/copias/hub/Sistemas-2027.xlsx` (lida com openpyxl).

## 3. Papel no ecossistema
São **ferramentas de TI para os agentes de IA**, não sistemas de negócio:
- **Graphify** — [REAL] já em uso: há `graphify-out/` em vários repositórios (ex.: `~/projetos/Promo_Lux_V2/graphify-out`,
  `~/projetos/Brindes_Sicoob_V2/graphify-out`) e rotina noturna (memória `graphify-semantico-noturno.md`).
- **OmniRoute** (roteador de LLMs para economizar tokens) — testado e **descartado**: chegou a ser provedor da fábrica
  de agentes Hermes (`localhost:20128`), estava fora do ar e foi removido dos `config.yaml` em 08/10/2026
  (`~/projetos/Zapp_Web_V2/docs/audits/AUDITORIA_AGENTES_2026-10-08.md:22,46`).

## 4. Fora do escopo / lacunas
Nenhuma ideia de sistema **de negócio** (vendas, compras, produção, logística) está registrada nessa pasta. As ideias de
sistemas novos de negócio estão espalhadas no acervo de IA (`~/Acervo-IA`) e nas pastas `01 - Ideias e Requisitos`
de cada sistema.

## 5. Fontes
- `\\192.168.1.200\Gestão\40 - SISTEMAS\_Ideias de Novos Sistemas\Sistemas 2027\Sistemas - 2027.xlsx`
- Script de listagem: `~/projetos/_tmp/claude/manual/ps/hub-ls.ps1`
