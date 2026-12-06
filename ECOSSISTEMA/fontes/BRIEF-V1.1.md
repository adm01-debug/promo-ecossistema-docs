# Brief comum — aplicar as correções e publicar a VERSÃO 1.1 do Manual do Ecossistema

Você edita capítulos em `~/projetos/_tmp/claude/manual/capitulos/` (cópia intacta da 1.0 em `capitulos-v1.0-original/`).
Edite SÓ os arquivos que o seu ID recebeu. Outros editores trabalham nos demais ao mesmo tempo.

## Fontes das correções (leia as partes que tocam seus capítulos)
- `~/projetos/_tmp/claude/manual/validacao/V1-COMERCIAL.md` (e frag-A..D) — comercial, P01–P19
- `.../validacao/V2-OPERACAO.md` — operação, P20–P45
- `.../validacao/V3-CONSISTENCIA.md` — contradições, referências quebradas, estrutura (seção 4 tem blocos prontos)
- `.../validacao/V4-DADOS.md` — Parte 2, dados mestres, portas de escrita
- `.../validacao/V5-ACERVO.md` — regras e decisões do dono que faltavam
- `.../validacao/V6-SERVIDOR-BITRIX.md` — se já existir quando você começar (servidor/Bitrix/n8n)
- **Fonte de maior autoridade sobre regras de negócio:** `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`
  §4 (arquitetura e fluxo real aprovados 25–26/11), §4.2 (crédito), §5.3 (catálogo de eventos), §7 (decisões D1–D60), §7.3 (regras RN-01..RN-36).
  Quando o manual 1.0 contradiz uma decisão/regra do dono, **vale o dono**; cite "(RN-xx)" ou "(decisão plano-Dxx de 26/11)".
  Se duas regras do dono se contradizem (ex.: D16 modo fiscal padrão no cliente × RN-18 vendedor obrigado a escolher sem padrão), NÃO escolha:
  registre como "CONFLITO NAS DECISÕES DO DONO" e mande para a Parte 10.

## Regras de correção (valem para todos)
1. **Critério do dono (06/12): nenhum sistema está em produção; todos estão em implantação.** Tabela vazia, "0 uso", "ninguém usa",
   "dados de teste", "kanban parado" NÃO são falha nem prova de que algo não funciona. Reescreva toda frase desse tipo.
   Avalie CONSTRUÇÃO. Use só estas 5 marcas (substituem [REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA] e variações):
   - **[CONSTRUÍDO]** — existe no código e já foi exercitado (teste, dado de teste ou execução registrada)
   - **[CONSTRUÍDO, SEM TESTE]** — existe no código, nunca exercitado de ponta a ponta
   - **[PARCIAL]** — parte construída; diga o que falta
   - **[A CONSTRUIR]** — só no plano
   - **[DEFEITO]** — construído, mas o código faz a coisa errada (ex.: envia ao banco antigo) — diga o quê e onde (arquivo:linha)
   Contagens só entram como prova de exercício ("exercitado em teste: 160 análises de teste"), nunca como "não funciona".
2. **Numeração de decisões:** decisões da Parte 10 do manual passam a **DD-01..DD-nn**; decisões dos planos antigos = **plano-Dnn**;
   regras do dono = **RN-nn**; dias de prazo = "Dia 1, Dia 2…". Nunca use "D-xx" ou "Dxx" solto.
3. Não invente: cada afirmação nova precisa de fonte (arquivo:linha, consulta, caminho do Acervo/servidor). Sem prova → "NÃO VERIFICADO".
4. Leitor = dono, não-dev: frases curtas, efeito no negócio; jargão técnico só entre crases e uma vez explicado.
5. Diff mínimo: corrija o que está errado, acrescente o que falta; não reescreva o que está certo.
6. Nunca copie segredo (chave, token, senha, webhook). Nada de dado pessoal além de nome e cargo.
7. Somente leitura em repositórios, bancos, Bitrix, n8n e servidor (para conferir algo). Escreva só nos seus capítulos e no seu registro.
8. Português do Brasil.

## Entrega
- Seus capítulos editados no lugar.
- `~/projetos/_tmp/claude/manual/validacao/MUDANCAS-<SEU-ID>.md`: lista de cada mudança (capítulo, trecho antes→depois em 1 linha,
  achado de origem V?-xx), e lista de achados que você NÃO aplicou com o motivo (ex.: pertence a outro capítulo — diga qual).
- Resposta final: só o caminho do registro e 5 linhas de resumo.

## REGRA NOVA DO DONO (06/12, mensagem direta — autoridade máxima)
Quantidades de compra e da O.S.:
- O **Supply mostra ao Compras** quantas peças foram vendidas e quantas devem ser compradas: **+2% na maioria dos casos** (perdas de
  gravação etc.); **vidros e porcelanas: +3%**.
- **Peças lisas (personalizadas na Promo):** a O.S. criada no **Promo Design** traz **a quantidade vendida** e **a quantidade liberada
  pela triagem (Estoki) para personalização**.
- **Peças fabricadas:** a O.S. já sai com **+2%** para o fabricante terceirizado fabricar.
Cite como "regra do dono, 06/12/2026". Isso substitui o "tiragem +2% padrão" genérico. Verifique no código (só leitura) se Supply e
Design já têm esses campos e marque com as 5 marcas (ex.: [A CONSTRUIR] se não existir).
