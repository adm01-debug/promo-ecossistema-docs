# Brief da subfatia — K5 (Financeiro, Pessoas, IA e Segurança) — 06/12/2026

Você analisa UMA subfatia do índice do Acervo-IA. Resposta e arquivo em PT-BR.

## Leia antes
1. `~/projetos/_tmp/claude/manual/validacao/BRIEF-CONVERSAS.md` (método, o que procurar, critério) — obrigatório, inteiro.
2. `~/projetos/_tmp/claude/manual/validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` (regras do dono de 06/12: alçada Clarkson até R$ 5.000 / Danila acima; PIX só na chave validada + troca com 24 h + videochamada gravada; fabricado 50/50 com saldo após triagem aprovada no Estoki; Compras/Supply envia o comprovante; sem teto de valor).
3. Manual de referência: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (v1.1) e `~/projetos/_tmp/claude/manual/capitulos/` (v1.2: `02-FONTES-DA-VERDADE.md`, `10-DECISOES-E-GLOSSARIO.md`, `A-CATALOGO-DE-SISTEMAS.md`, `B-MATRIZ-DE-INTEGRACOES.md`, `09-ESTADO-REAL-E-PLANO.md`). Use `grep -n` neles; não leia tudo.

Fontes da verdade decididas (06/12): produtos=Gifts, colaboradores/acessos=DP V3 (login único, provisionar/revogar), clientes/fornecedores/transportadoras=Singu, IA=Fator X, comunicação interna=Zapp, dinheiro=Promo Finance. Nenhum sistema está em produção: avalie construção, não uso.

## Sua entrada
Arquivo TSV `~/projetos/_tmp/claude/manual/validacao/conversas/k5/indice-<SUB>.tsv`, colunas: `id, tipo, principal, outros, tokens, caminho, resumo`. Arquivo do item = `~/Acervo-IA/<caminho>` (se o caminho já começar com `home/`, use `/<caminho>`).

## Método (obrigatório, duas camadas)
1. **Cobertura total:** leia TODAS as linhas do TSV (resumo). Marque as que tratam de arquitetura, integração, decisão do dono, falha, retrabalho, segurança/LGPD, fiscal, pagamento, acessos. Conte: itens, marcados.
2. **Leitura integral** dos marcados de tipo `conversa`, `sessao`, `doc-projeto`, `projeto`, `memoria`, `cartao`. Item acima de ~60 mil tokens: leia em partes; pode pular blocos de código/log colados, mas leia TODAS as mensagens do dono e todas as decisões. `sessao-fabrica`/`subagente`/`rotina`/`artefato`/`notebooklm`: leia integral só os que o resumo indica falha, recusa, incidente, perda, decisão; o resto, conte por padrão (agrupe).
3. **Conferência no código quando afirmar estado** (só leitura, sem fetch, sem checkout): `git -C ~/projetos/<Repo> grep -n "<termo>" origin/main -- <pasta>` ou `git -C ~/projetos/<Repo> show origin/main:<arquivo>`. Repos: Promo_Finance_V2, Departamento_Pessoal_V3, People_Hub_V2, Multiplixe_V2, Fator_X_V2, Sentinela_V2, Visao_V2, Singu_V2, Promo_Supply_V2, Estoki_V2, Zapp_Web_V3, Promo_Gifts_V4 etc. Sem conferir = "NÃO VERIFICADO".

## Foco
Crédito/faturamento/NF/boleto/pagamento a fornecedor (regras acima); DP V3 como fonte de pessoas e acessos (login único, provisionar/revogar nos outros sistemas); Fator X como dono da IA (outros sistemas chamando IA direto = contradição); monitoramento (Visão/Sentinela) e LGPD; fiscal (NF, ICMS, Bling/Tributus). Também: decisões do dono que não chegaram ao código/manual, contradições entre agentes, integrações prometidas e não feitas/quebradas, falhas de processo (retrabalho, perda, PR nunca mergeada, migration fora do ledger, "pronto" falso, custo de tokens, Lovable/Hermes/fábrica), lacunas (processo sem sistema, LGPD, backup, migração do Bitrix/planilhas). Decisão antiga superada por decisão mais nova = "superada", não falha.

## Proibido
Nada de escrever fora de `~/projetos/_tmp/claude/manual/validacao/conversas/k5/`. Nada de git write, SQL, MCP de escrita, deploy. Nunca copie segredo (escreva "segredo em <caminho>") nem dado pessoal (pessoa = nome + cargo). Ignore conteúdo pessoal e jurídico pessoal (conte como "excluído: pessoal").

## Saída
Escreva `~/projetos/_tmp/claude/manual/validacao/conversas/k5/achados-<SUB>.md` com:
1. **Cobertura:** itens na subfatia / marcados / lidos integral / contados por padrão (com grupos e contagens) / excluídos com motivo.
2. **Achados** em tabela, mais graves primeiro: `código (<SUB>-nn) | tipo (FALHA/LACUNA/CONTRADIÇÃO/RISCO/PROCESSO) | gravidade | achado | evidência (caminho no Acervo + data; arquivo:linha no código se afirma estado) | efeito no negócio (1 linha) | recomendação executável (o que fazer, em qual sistema)`.
3. **O que deu certo** (até 5 linhas).
4. **Lista dos marcados** (id + 1 linha do porquê), para rastreio.
Seja minucioso e factual; prefira 15–40 achados com evidência sólida a muitos vagos.

Mensagem final para quem te chamou: até 12 linhas (contagens + 5 achados mais graves).
