# BRIEF — estudo exaustivo dos fluxos do n8n (n8n.atomicabr.com.br), 06/12/2026

Pedido do dono (aprovado): "seja exaustivo e minucioso" — abrir os ~253 fluxos nó a nó, só lendo, e para cada um registrar: o que dispara, o que faz e onde grava, que regra de negócio esconde, se tem segredo exposto, e qual sistema novo assume o papel dele quando o Bitrix24 sair.

## Acesso (SÓ LEITURA)
- Conector **`N8N - MCP - V JUCA`**: use apenas `n8n_list_workflows` (paginando com `cursor` até acabar; `limit` 50) e `n8n_get_workflow` (por id). Se precisar de uso real: `n8n_list_executions` / `n8n_failed_executions` (só contagem e datas; nunca o conteúdo de dados de cliente).
- **Proibido**: qualquer ferramenta que crie, altere, ative/desative, execute, teste, replay, retry, apague, importe/exporte, compartilhe, mexa em credencial/variável/vault/agenda/SLA. Nada de `execute_workflow`, `activate`, `update`, `delete`, `bulk_*`, `retry`, `replay`, `scheduler_*` de escrita.
- As respostas trazem o fluxo inteiro, **inclusive tokens em URLs e cabeçalhos**. **Não salve o JSON cru em disco** e nunca copie valor de segredo: registre só "segredo em <nó> (<tipo: token de webhook Bitrix / chave de API / senha>)". Hosts e caminhos sem o token podem ir (ex.: `promobrindes.bitrix24.com.br/rest/<usuário>/***/im.message.add`).
- O que já existe: `~/projetos/_tmp/claude/manual/capitulos/08b-N8N-AUTOMACOES.md` (11 fluxos lidos nó a nó), `08-BITRIX24-DE-PARA.md`, `validacao/V6-SERVIDOR-BITRIX.md` §2.C, `validacao/n8n/lista-200-nome-asc.tsv` (200 primeiros por nome). Regras do dono e decisões: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (v1.2; Parte 2 fontes da verdade, Parte 3 jornada P01–P46, Parte 7 eventos, Parte 10 DD-nn) e `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md`.

## Divisão
Liste todos os fluxos (paginando), ordene por **nome** (ordem alfabética simples, sem acento importar) e pegue a sua faixa de posições (1-based) indicada no seu prompt. Se o total mudar, use o total real.

## Para CADA fluxo da sua faixa (nada por amostra)
| campo | conteúdo |
|---|---|
| id · nome · ativo? · criado/alterado | |
| Gatilho | webhook (caminho, sem token; quem chama, se der para saber), agenda (cron), manual, evento de app, sub-fluxo |
| O que faz, passo a passo | em português simples: lê de onde → transforma → grava/manda para onde (Bitrix SPA/campo/etapa, Supabase de qual sistema + tabela/função, Zapp/Evolution, e-mail, planilha, API de fornecedor/transportadora, IA) |
| Regra de negócio escondida | prazos, cálculos (+2%, comissão, frete), filtros, responsáveis fixos, aprovações, horários |
| Segredos | "nenhum" ou onde (sem valor) |
| Dependência do Bitrix | sim/não (o que lê/grava no Bitrix) |
| Herdeiro | sistema novo que assume (Champions, Gifts, Supply, Design, Fast, Estoki, Loggi, Lalamove, Finance, Singu, Zapp, DP V3, Fator X, Hello, Lux…) ou "n8n continua como motor gravando no dono" ou "desligar (morto/teste/duplicado)" — com o passo da jornada (P-nn) / RN / DD ligado |
| Estado no herdeiro | 5 marcas [CONSTRUÍDO] [CONSTRUÍDO, SEM TESTE] [PARCIAL] [A CONSTRUIR] [DEFEITO] com evidência arquivo:linha (`git -C ~/projetos/<Repo> grep … origin/main`, só leitura) |
| Uso real | última execução / falhas recentes (só contagem e data), se consultou |

## Saída
`~/projetos/_tmp/claude/manual/validacao/n8n/N8N-<ID>.md`: (1) resumo em 10 linhas; (2) tabela completa da faixa (todos os fluxos); (3) regras de negócio novas para o manual, com "Onde entra" e texto pronto; (4) contradições com regras do dono (vale o dono); (5) lista de segredos por fluxo (sem valores) para troca; (6) fluxos mortos/duplicados/teste (listar, não propor apagar). PT-BR para não-dev. Resposta final: caminho + 5 linhas.
