# MUDANÇAS — E16 (versão 1.3, 06/12/2026)

Arquivos do E16: `capitulos/10-DECISOES-E-GLOSSARIO.md`, `capitulos/00-CAPA-E-VISAO-GERAL.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md` e os novos `capitulos/LEIA-PRIMEIRO-AGENTES-IA.md` e `capitulos/indice-maquina.json` (gerado por `validacao/e16/gera_indice.py`, validado com `python3 -m json.tool`).
Estado das PRs conferido com `gh pr list/view` em 06/12/2026 22:44 UTC (só leitura). Leitura de código só em `origin/main` (Zapp `docs/contexto/regras/manual/regras.md`, `voice_command_logs_lgpd.sql`, `supabase/config.toml` de cada repo).

## 1. Parte 10 — aplicado

| Onde | Antes → depois | Origem |
|---|---|---|
| Cabeçalho "Como ler os códigos" | só DD/plano-D/RN → + faixa DD-88..120 da v1.3 e o código **DEC-nn** (01–05 aprovadas) | BRIEF-V1.3; anexo do plano §4; BRIEF-EXECUCAO |
| 10.1 DD-17 | + DEC-03 (Bling com 3 contas; 4 emitentes na SPA 1790 = NÃO VERIFICADO; `bling-proxy/index.ts:807` [DEFEITO]) | DEC-03; E11 pergunta 3 |
| 10.1 DD-41 | + Singu #557 mesclada, #561 aberta; teto "por closer" (FA-49) | gh; FA-49 |
| 10.1 DD-43 | + sem teto explícito; `pix_accounts` já existe (FA-14); Finance #772 e Supply #865 abertas; travas T1–T9 | brief; FA-14; gh |
| 10.1 DD-45 | "merge NÃO VERIFICADO" → #3714 mesclada 22:09 UTC e aplicada (prova do brief); 0 mensagens apagadas | gh; corpo da #3714; BRIEF-V1.3 |
| 10.1 novas | **DD-88** (com todos os complementos: quem vê onde, 3 quadros do Finance, manuseio próprio no Fast, Zapp "Minhas tarefas", promo-tarefas/DEC-01, robôs, travas, Task Gifts), **DD-89** (DEC-02 feriados; DP #1045), **DD-90** (não consertar legado), **DD-91** (cards de teste), **DD-92** (SPAs antiga + 2.0 somam), **DD-93** (regras do Zapp de 03/11–13/11 e 07/10–25/10), **DD-94** (decisões comerciais/operacionais da FA-50), **DD-118** (vale 30% aplicado, DP #1042; pendências viram RB-226/227 — pedido do coordenador) | anexos de tarefas, automação, plano; regras.md do Zapp; FA-47; FA-50; mensagem do coordenador |
| 10.1 **DD-120** (pedido do coordenador) | chave PIX do fornecedor: dono Singu (RB-015, `pix_accounts`); Finance com cópia de leitura `fornecedor_chaves_pix` (#772) alimentada por `fornecedor.chave_pix.validada/bloqueada`; até o RB-015 a validação fica no Finance e migra; resolve MUDANCAS-E17 linhas 50/57 | mensagem do coordenador; MUDANCAS-E17 |
| 10.2 DD-23 | + lista completa da rotação (FA §6 bloco 2) e segredos por fluxo (N1–N5 §5); DEC-17 | FA §6; N8N |
| 10.2 DD-55 | + regras reais dos 9 fluxos "Campeonato" (diária só ao 1º, ativação R$ 100 > R$ 5 mil, semanal, fim de mês, Série B, bolão, corte 17:50, prêmio 18:00, ranking sem nome) | N8N-N5 §3 R1–R3, §4; N8N-N3 R-N3-04 |
| 10.2 DD-79 | marcada "SLA DECIDIDO em 03/11; só CSAT pendente" | regras.md §4.1/§8 |
| 10.2.6 nova | DEC-06..DEC-19 com recomendação, cartões, DD que fecham e nº da pergunta E11 (as 13 perguntas do Bitrix ficaram mapeadas) | anexo do plano §4; MUDANCAS-E11 §5 |
| 10.2.7 nova | DD-95..DD-99 (acessos §6 + aprovar o desenho) e **DD-119** (SDR edita cadastro de outro vendedor — pedido do coordenador) | anexo de acessos §0, §2.6, §4, §6; ACESSOS-TELAS; MUDANCAS-E12 |
| 10.2.8 nova | DD-100 (prazo da 1ª peça e da O.S. no Fast); mapa das 5 decisões do anexo de automação | anexo de automação §5 |
| 10.2.9 nova | DD-101 (voz do Zapp), DD-102 (vale dia 12 × 14 e teto), DD-103 (telefonia), DD-104 (cookie/raspagem) | `voice_command_logs_lgpd.sql:59-67`; N8N-N3 285/R-N3-03; K3-11; N8N-N5 §4.5; FA §6 |
| 10.2.10 nova | DD-105..DD-117 (repos públicos, contador RR/SP e DIFAL, WhatsApp num fio, LGPD encarregado, dono único, reabrir DD-06/plano-D19, venda conjunta, rateio do frete, catálogo 98%, superadas, dúvidas do Zapp, cópias do legado, contas/rotinas/pré-aprovação) | FA-02, 11, 12, 14, 25, 33, 39, 43, 46–53, 55; regras.md §9 |
| 10.3 | DD-11, DD-27 (DEC-05/DEC-04), DD-26 e DD-30 (DEC-04, pendência ao contador), DD-29 (DD-48) marcadas; parágrafo de estado | DEC-04/05; DD-48 |
| 10.3.1 | + RN-18 × plano-D16 resolvido; destino da O.S.; NF automática (condição cumprida); sem teto; RN-12 superada (DIV-G06); vale 40→30%; SLA do Zapp | E11 §5; anexo de automação §5; DP #1042 |
| 10.3.2 | + cadência D+1/3/5; 8 divergências do B2 §5; campeonato por e-mail/bot; NF apagada no n8n; vale no n8n | FA-50; BX-B2 §5; N8N-N5 §4; N8N-N3 |
| Glossário | + 30 termos (promo-tarefas, WorkItem, quadro, robô, gatilho, trava e famílias T/D/F/C/K/O, 2ª aprovação, modo ensaio, legado, herdeiro, "Legado ensina", cartão RB, onda, lote de migrations, DEC, FA, códigos K/C/N/B/V/E, alçada de pagamento, homologação, Central de Acessos/promo-acessos, papel/nível, NEG, `acesso_pode`, quebrar o vidro, SPA antiga/2.0, modelo de etapa, Booking, Fale Fácil, outbox/inbox, malha); "Robô / BizProc" e "Alçada" ajustados | anexos novos |

## 2. Capa — aplicado
Versão 1.2 → **1.3** com "o que mudou" (5 itens); link aos registros 1.2/1.3; entrada para agentes (LEIA-PRIMEIRO + JSON); lista de anexos com os 6 novos; item 16 (guia) e 17 (`fontes/`, convenção = espelho de `validacao/`, lista completa e o que não se publica); tabela de códigos + DEC/RB/FA/P; "Como ler" + 2 linhas; **Task Gifts** corrigido para "gamificação, não é sistema de tarefas" (E11 Parte 6; DD-88; TG-01).

## 3. Cobertura — aplicado
§1 + 4 linhas (N1–N5, B1–B3, telas, K1–K6); §6 e §7 com aviso "superado na v1.3"; **§10 novo**: tabela de 20 leituras (V, COB-C1..C6, N1..N5, B1..B3, telas de robôs, telas de acessos, pesquisa de acessos, K1..K6, repositórios, PRs), §10.2 o que ficou de fora e por quê (12 linhas), §10.3 contas de conferência (305 fluxos; 457/458 funis; etapas 3.227 × 3.228, diferença de 1 não reconciliada).

## 4. Arquivos novos
- `LEIA-PRIMEIRO-AGENTES-IA.md`: ecossistema em 15 linhas; regras permanentes; mapa de capítulos, anexos e fontes; tabela de 20 famílias de códigos; estado da execução (15 PRs com link e estado); próximos cartões (Onda 0 e 1); o que nunca fazer; como validar.
- `indice-maquina.json`: 29 sistemas (repo + `project_id` do `config.toml`, sem chaves; dono de quais dados), 139 decisões (120 DD + 19 DEC, com status e data), **228 cartões** (onda, flags do dono, dependências), 56 FA (gravidade, grupo A–I), 47 eventos (origem, destinos, marca; a Parte 7 §3 cresceu durante a edição), 238+ arquivos publicados. Script: `validacao/e16/gera_indice.py` (rodar com `python3 -I`).

## 5. Não aplicado / atenção
- **Plano passou de 224 para 228 cartões durante a edição** (RB-225 a RB-228, outro editor): contagens ajustadas nos meus arquivos; o resto do plano não é meu.
- **`project_id` de alguns repos diverge do `AGENTS.md`** (ex.: Zapp V2: config `tnnnlkbymytvtqngbbqh`, que é o banco oficial pela #3714; Supply, Loggi, Lalamove, Estoki, Multiplixe citam outros refs no AGENTS.md). O JSON diz "conferir no AGENTS.md, que vence"; não resolvi a divergência.
- **Prova da aplicação da #3714** (0 jobs, 36.500, ledger) veio do brief; não refiz a consulta ao banco.
- **Deploy do DP #1042** ("em produção", segundo o coordenador): NÃO VERIFICADO por mim.
- **Pasta `fontes/` e `anexos/REGISTRO-DE-MUDANCAS-1.3.md`** são citados como publicados; dependem do script de montagem da v1.3 (o `montar-v1.2.sh` não copia anexos novos nem `fontes/`: o `fix()` precisa das regras `capitulos/anexo-X.md → anexos/X.md` para os 6 anexos novos, e LEIA-PRIMEIRO/JSON vão para a raiz).
- **Códigos de trava D1–D14 e K1–K3** colidem com plano-Dnn e com a análise K1–K6; não renomeei (são do anexo de automação, de outro editor) — registrei o aviso no glossário e no guia.
- **Recomendações novas da engenharia sem fonte do dono** (marcadas como recomendação): DD-100 (prazos), DD-101, DD-102 (dia 14/15), DD-109 (treinamento no Multiplixe), DD-111, DD-112 (rateio por peso), DD-115.
- "Reativação 45 dias antes" (FA-50): objeto do prazo NÃO VERIFICADO.
- Divergência 10 × 12 contas paradas no anexo de acessos (§6 × §0): registrada na DD-98, não reconciliada.
