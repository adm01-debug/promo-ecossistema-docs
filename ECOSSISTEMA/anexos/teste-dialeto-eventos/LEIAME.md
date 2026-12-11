# Os dois dialetos de assinatura: a prova do problema e a correção testada

São dois testes que rodam, no mesmo diretório:

| Arquivo | O que prova |
| --- | --- |
| `teste-dialeto.ts` | que hoje as duas pontas **não** se entendem (6 verificações) |
| `teste-compativel.ts` | que `conferir-compativel.ts` faz as duas se entenderem **sem** abrir brecha (13 verificações) |

## 1. O problema: `teste-dialeto.ts`

Prova, rodando, que um evento assinado pelo kit RB-004 é recusado pelos receptores
em produção hoje, e vice-versa — nos dois sentidos, com dois controles para que o
teste não passe por falso-negativo. É a evidência da seção 11.4 e 11.7 do capítulo
`capitulos/C-PAPEIS-E-FRONTEIRAS.md`.

O teste não contém segredo nenhum: usa um segredo de teste, igual nos dois lados,
justamente para mostrar que **mesmo com o segredo certo** as duas pontas não se
entendem. Nenhuma chamada de rede, nenhum banco.

## Como rodar

Os dois módulos de assinatura não são copiados para cá (ficariam desatualizados em
silêncio). Busque-os na origem e rode:

```bash
mkdir -p /tmp/dialeto && cd /tmp/dialeto
cp <este-diretorio>/teste-dialeto.ts .
gh api repos/adm01-debug/promo-tarefas/contents/edge/_shared/promo-tarefas/assinatura.ts \
  --jq .content | base64 -d > kit-assinatura.ts
git clone --depth 1 --filter=blob:none --sparse https://github.com/adm01-debug/Promo_Champions_V2.1 ch
git -C ch sparse-checkout set supabase/functions/_shared
cp ch/supabase/functions/_shared/webhook-auth.ts champions-webhook-auth.ts
node --experimental-strip-types teste-dialeto.ts
```

Precisa de Node 20 ou mais novo (usa WebCrypto e `--experimental-strip-types`).

## Saída esperada

```
OK   | assinaturas diferentes com o mesmo segredo | kit=06ed7acfda0e504d… champions=cb540e81235b7ff0…
OK   | receptor Champions recusa evento do kit | recusou (hmac_mismatch)
OK   | receptor do kit recusa evento sem carimbo | motivo=carimbo_invalido
OK   | receptor do kit recusa assinatura só do corpo | motivo=assinatura_invalida
OK   | CONTROLE: kit aceita o próprio evento | ok=true
OK   | CONTROLE: Champions aceita o próprio evento | iguais

RESULTADO: todas as 6 verificações passaram
```

Se um dia o teste passar a falhar nos dois primeiros itens, é boa notícia: significa
que os dialetos convergiram.

## 2. A correção: `conferir-compativel.ts` + `teste-compativel.ts`

`conferir-compativel.ts` é a implementação proposta para o kit
(`promo-tarefas/edge/_shared/promo-tarefas/assinatura.ts`): acrescenta
`conferirAssinaturaCompativel`, que aceita os dois dialetos sem mexer na
`conferirAssinatura` que já existe. As regras que importam:

- **fail-closed**: sem segredo configurado, recusa (motivo `sem_segredo`).
- **veio carimbo → só o dialeto do kit vale.** Assinatura só-do-corpo não é aceita
  como alternativa; senão bastaria mandar um carimbo qualquer para burlar a janela.
- **não veio carimbo** → modo `transicao` aceita o dialeto de hoje; modo `estrito`
  recusa com motivo `carimbo_exigido`. O receptor sobe em `transicao`, os emissores
  passam a carimbar, e aí o receptor vira `estrito` — sem nova versão do receptor.
- **rotação**: vários segredos, o primeiro é o atual.

O teste usa os **módulos reais das duas pontas** para produzir as assinaturas
(`assinar` do kit e `hmacSha256Hex` do Champions), então ele não pode passar por
uma assinatura inventada aqui dentro. O relógio é fixo (`agoraMs` passado à mão),
então a janela é testada de verdade e o teste não fica instável.

```bash
cd /tmp/dialeto
cp <este-diretorio>/conferir-compativel.ts <este-diretorio>/teste-compativel.ts .
node --experimental-strip-types teste-compativel.ts
```

Saída esperada (13 linhas `OK` e o total):

```
OK   | aceita evento do kit (Singu) | {"ok":true,"dialeto":"kit"}
OK   | aceita evento do Champions/Finance | {"ok":true,"dialeto":"corpo"}
OK   | aceita hex sem prefixo | {"ok":true,"dialeto":"corpo"}
OK   | recusa corpo alterado (corpo) | {"ok":false,"motivo":"assinatura_invalida"}
OK   | recusa corpo alterado (kit) | {"ok":false,"motivo":"assinatura_invalida"}
OK   | recusa carimbo fora da janela | {"ok":false,"motivo":"fora_da_janela"}
OK   | recusa carimbo malformado | {"ok":false,"motivo":"carimbo_invalido"}
OK   | fail-closed sem segredo | {"ok":false,"motivo":"sem_segredo"}
OK   | recusa sem assinatura | {"ok":false,"motivo":"sem_assinatura"}
OK   | modo estrito exige carimbo e mantém o kit | {"ok":false,"motivo":"carimbo_exigido"} / {"ok":true,"dialeto":"kit"}
OK   | rotação aceita o segredo anterior | {"ok":true,"dialeto":"corpo"}
OK   | recusa segredo errado nos dois dialetos | {"ok":false,"motivo":"assinatura_invalida"} / {"ok":false,"motivo":"assinatura_invalida"}
OK   | não rebaixa: assinatura do kit sem o carimbo é recusada | {"ok":false,"motivo":"assinatura_invalida"}

RESULTADO: todas as 13 verificações passaram
```

## Onde isto foi aplicado (11/12/2026)

A conferência saiu do anexo e entrou no kit, em duas etapas, as duas em `main`:

| PR | Commit em `main` | O que entrou |
| --- | --- | --- |
| [promo-tarefas #19](https://github.com/adm01-debug/promo-tarefas/pull/19) | `fd66d8a` | `conferirAssinaturaCompativel`, `assinarCorpo`, `lerModoAssinatura` em `edge/_shared/promo-tarefas/assinatura.ts`; `lerPostAssinado` com 4º parâmetro `modo` |
| [promo-tarefas #20](https://github.com/adm01-debug/promo-tarefas/pull/20) | `b06e09a` | `criarHandlerRecebedor` aceita `modoAssinatura`; `edge/eventos-inbox` e `edge/tarefas-inbox` leem `PROMO_EVENTOS_ASSINATURA` |

Rodado no `main` publicado (`b06e09a`), com Deno 2.9.9:

```
deno test --node-modules-dir=none \
  edge/_shared/promo-tarefas/recebedor.dialeto.test.ts \
  edge/_shared/promo-tarefas/assinatura.compativel.test.ts
ok | 14 passed | 0 failed
```

O `recebedor.dialeto.test.ts` atravessa o handler de verdade com a requisição montada
como os emissores de hoje mandam — só `x-webhook-signature`, nenhum `x-timestamp`:

- padrão de hoje → **401 `carimbo_invalido`**, caixa de entrada com 0 eventos;
- com `PROMO_EVENTOS_ASSINATURA=transicao` → **200**, 1 evento na caixa, `tipo` e
  `ids.champions_pedido_id` preservados;
- o dialeto do kit → 200 nos três modos (sem variável, `estrito`, `transicao`).

## O que isto ainda NÃO é

Sem a variável `PROMO_EVENTOS_ASSINATURA` setada, **nada mudou em produção**: o padrão
é `estrito` e um evento do dialeto de hoje continua levando 401, como mostra o
`teste-dialeto.ts`. Faltam dois atos de operação, nenhum deles executável desta sessão:
setar a variável no projeto Supabase do kit (não há conector dele aqui — a listagem de
projetos devolve vazio) e publicar a edge `eventos-inbox` (este repositório não tem
workflow de deploy dessas edges).

O dialeto `corpo` não tem carimbo e por isso **não** protege contra réplica. É de
propósito que ele exija a variável e nunca valha por padrão: é ponte de transição, não
destino.
