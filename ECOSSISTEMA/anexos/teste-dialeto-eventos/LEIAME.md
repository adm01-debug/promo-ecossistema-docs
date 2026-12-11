# Teste de compatibilidade entre os dois dialetos de assinatura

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
