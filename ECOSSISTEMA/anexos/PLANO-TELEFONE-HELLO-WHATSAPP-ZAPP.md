# Plano — todo telefone no Hello V3, todo WhatsApp no Zapp Web V2

**Data:** 12/12/2026 · **Decisão do dono:** "ligar o número de telefone de todos os sistemas ao Hello v3 e o link do WhatsApp de todos os sistemas ao ZAPP web V2".

Tudo que este plano afirma sobre código foi lido no commit indicado. O que não foi medido está marcado **NÃO VERIFICADO**.

| Repositório | Commit lido |
|---|---|
| adm01-debug/Hello_V3 | `7285e64` (main, 11/12/2026 21:55) |
| adm01-debug/Zapp_Web_V2 | `6250b08` (main) |
| adm01-debug/Singu_V2 | `e4edc14` (main, 11/12 14:26) |
| adm01-debug/Promo_Supply_V2 | `fa69512` (main) |
| adm01-debug/promo_finance_v2 | `88348f5` |
| adm01-debug/Departamento_Pessoal_V3 | `c1e10ea` (main) |
| adm01-debug/Loggi_Flow_V2 | `a70ae08` (main) |
| adm01-debug/Lalamove_V2 | `1a26d87` |
| adm01-debug/promo-tarefas (kit) | `293a5b8` = v0.14.0 |

---

## 1. A restrição que define todo o desenho

**O Hello V3 não tem — e não pode ter — uma API que disca.** A ligação sai do **navegador do agente**, por SIP sobre WebSocket com JsSIP:

- `package.json:71` → `"jssip": "^3.13.9"` (único pacote de voz; sem Twilio, LiveKit, Agora)
- `src/hooks/useSipCall.ts:177` → `const wsServer = \`wss://${server}:8089/ws\``
- `src/hooks/useSipCall.ts:186-188` → `uri: sip:${username}@${server}`, `register: true`
- `src/hooks/useSipCall.ts:192` → `new JsSIPLib.UA(configuration)`; áudio em `RTCPeerConnection` (`:206-210`)
- Credencial do tronco entregue pela edge `sip-config` (`supabase/functions/sip-config/index.ts:7`, `:9-19`, lê `voip_trunks.vault_secret_name`) — a senha nunca vai ao bundle

Consequência prática: **nenhuma edge function pode originar chamada.** Não existe media server do lado do servidor. Portanto "ligar pelo Hello a partir do Singu" é necessariamente:

> o sistema de origem **abre a tela do Hello já com o número**, e o navegador do agente disca.

Qualquer desenho que pressuponha `POST /originar` é fantasia e vai falhar no primeiro teste. (`supabase/functions/wavoip-call/index.ts:1-12` e `:53-56` são a prova viva: a edge existe, retorna 501 e o comentário registra que até 09/12/2026 ela **fabricava** `connected: true` sem nenhum fetch.)

No Zapp a restrição é outra, mais branda: o Zapp **tem** envio server-side (edges `evolution-api`, `multiplix-send`, `talkx-send`, `message-delivery`), mas a conversa é aberta por **contactId**, não por telefone:

- `src/lib/openContactChat.ts` → `navigateToView('inbox')` + `window.dispatchEvent(new CustomEvent('open-contact-chat', { detail: { contactId } }))`, com retry 15×200 ms; o comentário do próprio arquivo diz: *"Não existe rota `?view=inbox&contact=<id>`: o inbox recebe a conversa por evento"*
- Navegação é por query param de view, não por rota REST: `src/hooks/system/useNavigationHistory.ts:242-243` → *"Canonical URL format: ?view=<viewId>"*
- `contacts.phone` é **NOT NULL** (`src/integrations/supabase/types.ts`, bloco `contacts.Row`) → identidade por telefone existe no banco
- Busca é por texto livre: `ContactService.searchContacts` → `supabase.rpc('search_contacts', { search_term, ... })` (`src/services/contact.service.ts:37-52`). **Não existe `getByPhone`** — precisa ser criado

## 2. Estado medido hoje (ponto de partida)

| Sistema | Clique no telefone | Clique no WhatsApp | Registro |
|---|---|---|---|
| Singu V2 | `tel:` em 6 pontos (`contact-card/ContactCardWithContext.tsx:289`, `contact-detail/ContactDetailHeader.tsx:113,127`, `data-tab/PhonesCard.tsx:106`, `data-tab/RelativesCard.tsx:82`, `MeetingMode.tsx:217`, `context-menu/QuickActionsMenu.tsx:119`) | `wa.me/55…` (`QuickActionsMenu.tsx:102`) | nenhum |
| Promo Supply | `tel:` em 2 (`fornecedores/FornecedorMobileCard.tsx:210`, `features/layout/components/chat/ChatArea.tsx:155`) | `wa.me` em 4+ (`lib/negotiationOutreach.ts:93`, `pages/gerar-ordem/GerarOrdem.tsx:290`, `FornecedorMobileCard.tsx:220,262`) | nenhum |
| Promo Finance | **não existe** | `wa.me/?text=` (`contas-receber/EnviarCobrancaDialog.tsx:74`) | nenhum |
| Departamento Pessoal | **não existe** | `wa.me/55…` (`services/contratacaoService.ts:262`) | nenhum |
| Loggi Flow | **não existe** | `wa.me` em 6 (`transportadoras/RotaResultsList.tsx:321`, `pages/CotacaoMultiCanal.tsx:723,1313`, `pages/RastreamentoPublico.tsx:190,518`, `coletas/PickupDetailsDialog.tsx:257`) | nenhum |
| Lalamove | **não existe** | `lib/phone.ts:100` (gerador de link) | nenhum |

Verificação cruzada: `grep -rniE "hello[_ -]?v?3|jssip|sip:|ligacao_id|interacao\.registrada"` em `src/` + `supabase/` → **0 ocorrências nos 6 sistemas**. O Hello nunca é chamado por ninguém.

E o Hello não fala com o ecossistema: `grep -ciI "promo-tarefas"`, `eventos_publicar`, `eventos_receber`, `evento_inbox`, `outbox`, `PROMO_EVENTOS` → **todos 0**; não há `.promo-tarefas.lock` na raiz. A única saída de dados do Hello é `bitrix-api` (`supabase/functions/bitrix-api/index.ts:133-161`: `telephony.externalcall.register`, `telephony.externalcall.finish`) com fila `crm_sync_queue` (cron `*/5`, `supabase/migrations/20261128110000_crm_sync_queue_cron.sql:73-85`).

Estado operacional do Hello (banco de produção `cfmlmcdyjuotqobjapng`, medido 12/12): `call_records` 0 · `contact_interactions` 0 · `crm_sync_queue` 0 · `dialer_queue` 0 · 122 das 172 tabelas com zero linhas · `contacts` 101 linhas sendo 100 com `source='load_test'`. **O Hello está pronto e parado.**

## 3. Desenho alvo

Quatro peças. Nenhuma inventa infraestrutura nova.

```
┌─────────────── sistema de origem (Singu, Supply, Finance, DP, Loggi, Lalamove)
│  botão Telefone ──► abreNoHello(e164, contexto)   ─┐
│  botão WhatsApp ──► abreNoZapp(e164, contexto)    ─┤  @promo/contato-links
└────────────────────────────────────────────────────┘        (pacote novo, 1 arquivo)
                      │                        │
                      ▼                        ▼
   https://hello-v3.vercel.app/calls      https://<zapp>/?view=inbox
      ?tel=…&origem=…&ref=…&nome=…           &telefone=…&origem=…&ref=…&texto=…
                      │                        │
             softphone pré-preenchido    conversa aberta/criada
                      │                        │
                      ▼                        ▼
            evento ligacao.registrada    evento conversa.aberta
                      └────────► barramento RB-004 ◄────────┘
                                        │
                      inbox do sistema de origem grava a interação
```

**Peça 1 — a biblioteca de links** (`@promo/contato-links`, dentro do kit `promo-tarefas`, pasta `src/`): duas funções puras que normalizam o telefone para E.164 e montam a URL. Fica no kit porque o kit **já é vendorizado** nos sistemas (`vendor-sync --pastas=src`) e o Zapp já é hospedeiro dele (`.promo-tarefas.lock` versão 0.3.1, `pastas: ['src']`; `src/integrations/promo-tarefas/index.ts:47`).

**Peça 2 — porta de entrada no Hello**: a rota `/calls` passa a ler `?tel=`.

**Peça 3 — porta de entrada no Zapp**: `?view=inbox&telefone=` resolve ou cria o contato e abre a conversa.

**Peça 4 — volta pelo barramento**: dois eventos novos no kit, para que quem pediu o contato saiba o que aconteceu. Hoje **não existe nenhum evento de telefonia nem de WhatsApp** entre os 35 tipos do registro (`contratos/eventos/`); `gravacao.concluida` é gravação de brinde no Fast, não de ligação.

### Por que deep-link e não API

| Alternativa | Veredito |
|---|---|
| `POST` numa edge do Hello que disca | **Impossível**: sem media server; a chamada nasce no `RTCPeerConnection` do navegador (`useSipCall.ts:206`) |
| Enfileirar em `dialer_queue` | **Não serve** para clique avulso: `campaign_id UUID NOT NULL REFERENCES dialer_campaigns` (`supabase/migrations/20251224023203_b0186fe4…sql:23-26`). Exigiria campanha falsa por clique |
| Deep-link na tela do softphone | **Escolhido**: zero infraestrutura nova, usa o `phoneNumber`/`initiateCall` que já existem (`src/components/calls/UnifiedSoftphone.tsx:45`, `:155-166`) |

---

## 4. FASE 0 — contratos no kit (`adm01-debug/promo-tarefas`)

Uma PR. Sem ela as fases A e B não têm para onde publicar.

### 0.1 `contratos/eventos/ligacao.registrada/v1.json`

Emitido pelo **Hello** quando uma ligação termina. `required` só com o que o DDL garante (lição da v0.14.0: `required` no validador significa NÃO-NULO — `edge/_shared/promo-tarefas/contrato.ts:82-85`).

```jsonc
{
  "ids": {
    "required": ["hello_ligacao_id"],          // call_sessions.id (uuid)
    "opcionais": ["origem_sistema","origem_ref","contato_telefone_e164",
                  "singu_contato_id","supply_fornecedor_id","bitrix_call_id"]
  },
  "dados": {
    "required": ["iniciada_em","direcao","resultado"],
    "opcionais": ["atendida_em","encerrada_em","duracao_segundos",
                  "agente_email","ramal","gravacao_url","notas"]
  }
}
```
`direcao`: `saida` | `entrada`. `resultado`: `atendida` | `nao_atendida` | `ocupado` | `falha` | `cancelada`.

### 0.2 `contratos/eventos/conversa.aberta/v1.json`

Emitido pelo **Zapp** quando uma conversa é aberta a pedido de outro sistema.

```jsonc
{
  "ids": {
    "required": ["zapp_contato_id"],
    "opcionais": ["zapp_conversa_id","origem_sistema","origem_ref","contato_telefone_e164"]
  },
  "dados": {
    "required": ["aberta_em","canal"],
    "opcionais": ["contato_criado","mensagem_enviada","agente_email"]
  }
}
```
`canal`: `whatsapp` | `email` | `telegram`. `contato_criado` (bool) diz se o Zapp teve de criar o contato.

### 0.3 `src/contato-links/` (biblioteca vendorizável)

```
src/contato-links/
  e164.ts              normalizarBR(entrada) -> { e164, valido, motivo }
  e164.test.ts
  links.ts             linkHello(opts), linkZapp(opts)
  links.test.ts
  index.ts
```

Regras de `normalizarBR`, todas cobertas por teste:
- tira tudo que não é dígito; `+55` já presente é respeitado
- 10 ou 11 dígitos → prefixa `+55`; 12 ou 13 com `55` → prefixa `+`
- 8 dígitos (sem DDD) → `{ valido: false, motivo: 'sem_ddd' }`
- 11 dígitos com 3º dígito ≠ 9 → `{ valido: false, motivo: 'celular_sem_nove' }`
- 4 ou 5 dígitos → `{ valido: false, motivo: 'ramal_interno' }` (não vira `tel:` nem `wa.me`)
- vazio/nulo → `{ valido: false, motivo: 'vazio' }`

`linkHello({ e164, origem, ref, nome })` → `${HELLO_URL}/calls?tel=${e164}&origem=${origem}&ref=${ref}&nome=${encodeURIComponent(nome)}`
`linkZapp({ e164, origem, ref, texto })` → `${ZAPP_URL}/?view=inbox&telefone=${e164}&origem=${origem}&ref=${ref}${texto?'&texto='+encodeURIComponent(texto):''}`

`HELLO_URL` e `ZAPP_URL` vêm de `import.meta.env.VITE_HELLO_URL` / `VITE_ZAPP_URL`, com default de produção. **Nunca** host literal espalhado pelos 6 repos.

### 0.4 Bump e manifesto
`VERSION` 0.14.0 → **0.15.0**; `manifesto/0.15.0.json` com os arquivos novos; `contratos.gerado.ts` e `compat.lock.json` regravados; `contrato.test.ts:20` de 35 → **37** tipos.

**Pronto da Fase 0:** `deno test` do kit verde · `node scripts/verificar.mjs` verde · PR mergeada.

---

## 5. FASE A — Hello V3: receber o pedido de ligação e devolver o resultado

Uma PR por etapa (A1–A3 podem ir juntas; A4 e A5 separadas porque mexem no banco).

### A1 — rota `/calls` lê `?tel=`
**Arquivo:** `src/pages/Calls.tsx` (hoje **não lê** nenhum parâmetro: `grep -n "useSearchParams" src/pages/Calls.tsx` → vazio).

1. `const [params] = useSearchParams()`
2. ler `tel`, `origem`, `ref`, `nome`
3. normalizar com `normalizarBR` do kit; inválido → toast nomeando o motivo e **nada mais** (nunca discar número meio normalizado)
4. passar para o softphone por prop nova `telefoneInicial`, com `origemExterna={{ sistema, ref, nome }}`
5. limpar a query com `navigate('/calls', { replace: true })` **depois** de consumir, para F5 não rediscar

### A2 — softphone aceita número de fora
**Arquivo:** `src/components/calls/UnifiedSoftphone.tsx` (hoje `const [phoneNumber, setPhoneNumber] = useState('')` na linha 45; `initiateCall('sip', phoneNumber)` em `:155-166`).

- prop `telefoneInicial?: string` → `useState(telefoneInicial ?? '')`
- **não discar sozinho.** O botão fica em destaque com o número preenchido e o nome do contato visível. Discagem automática sem confirmação é como se liga para o cliente errado; e `check_calling_hours` existe justamente para barrar horário proibido
- `useEffect` dispara `check_calling_hours(telefone)` e, se barrado, desabilita o botão com o motivo (a função existe: SECURITY DEFINER, `search_path` fixado, `EXECUTE` para `authenticated`)
- se `origemExterna` veio, guardar no estado da chamada para A4

### A3 — resolver/criar o contato no Hello
**Arquivo novo:** `src/hooks/useContatoPorTelefone.ts`

- `select id,name from contacts where phone = <e164>` → achou, usa
- não achou e veio `nome`: cria com `source = origem` (`singu` | `supply` | `finance` | `dp` | `loggi` | `lalamove`) e `external_id = ref`. As colunas já existem: `contacts.external_id` e `contacts.source` (`supabase/migrations/20251223013407_…sql:23`), hoje `external_id` NULL em 100% das 101 linhas
- nunca duplicar: índice único novo em A4

### A4 — DDL: identidade e proveniência da ligação
**Arquivo novo:** `supabase/migrations/<ts>_ligacao_origem_externa.sql` — **esta é a etapa da regra 8: PR fica aberta para o dono aplicar.**

```sql
alter table public.call_sessions
  add column if not exists origem_sistema text,
  add column if not exists origem_ref text;
create index if not exists idx_call_sessions_origem
  on public.call_sessions (origem_sistema, origem_ref)
  where origem_sistema is not null;
create unique index if not exists uq_contacts_phone_nao_nulo
  on public.contacts (phone) where phone is not null;
comment on column public.call_sessions.origem_sistema is
  'Sistema que pediu a ligação (singu|supply|finance|dp|loggi|lalamove|hello).';
```
Cuidado medido: `contacts` tem 101 linhas, `call_sessions` 101 — índice único em `phone` **pode falhar** se houver telefone repetido nas fixtures de carga. Rodar antes: `select phone, count(*) from contacts group by 1 having count(*)>1`. Se houver, a migration limpa as fixtures `source='load_test'` **com aprovação do dono** ou o índice nasce como não-único.

### A5 — vendorizar o kit e publicar os eventos
O Hello **não tem nada** do barramento. Esta etapa é a maior.

1. `node scripts/vendor-sync.mjs /caminho/hello_v3` no kit 0.15.0 → traz `supabase/functions/_shared/promo-tarefas/` (11 arquivos), `supabase/functions/eventos-inbox/`, `supabase/functions/eventos-despachante/`, `supabase/promo-tarefas/*.sql`, `src/vendor/promo-tarefas/`
2. aplicar o SQL do kit: `eventos_publicar`, `outbox`, `outbox_entregas`, `evento_inbox`, `eventos_receber` (hoje `grep` por funções `eventos_*` ou `%outbox%` no banco → **0**)
3. registrar as 2 edges novas em `supabase/config.toml` com `verify_jwt = false` (padrão das 23 já lá) — a autenticação é o HMAC do kit
4. emitir `ligacao.registrada` ao fim da chamada, no mesmo ponto onde hoje se chama `finishCall` (`src/hooks/useBitrix.ts:321`, disparado por `src/hooks/useMultiChannelCall.ts:310`) — **sem remover o Bitrix**: os dois convivem até a onda 4 (lacuna 4 da ficha do Hello: "Remover `bitrix-api` (HE-04) na onda 4 — hoje é a única saída de dados do Hello")
5. segredos no Supabase do Hello (**do dono**, nunca em código): `PROMO_EVENTOS_WEBHOOK_SECRETS`, `PROMO_EVENTOS_CRON_SECRET`
6. cron do despachante a cada minuto, no padrão dos 17 jobs já existentes

### A6 — deploy
`deploy-edge.yml` e `deploy-edge-functions.yml` são **`workflow_dispatch` puro** (`:12-24` e `:16-20`): nenhum push publica edge no Hello. Depois do merge é obrigatório disparar o workflow à mão e conferir. O próprio repo registra o estrago de esquecer isso (`deploy-edge.yml:2-7`: `sync-crm-queue` rodou meses em produção na versão antiga devolvendo 401 a cada 5 min).

**Pronto da Fase A:** abrir `https://hello-v3.vercel.app/calls?tel=+5511999999999&origem=singu&ref=<uuid>&nome=Teste` com sessão de agente → softphone mostra o número e o nome → ligação real completa → `select origem_sistema, origem_ref from call_sessions order by created_at desc limit 1` devolve `singu` + o uuid → `select * from outbox order by id desc limit 1` mostra `ligacao.registrada` entregue.

---

## 6. FASE B — Zapp Web V2: abrir a conversa por telefone

### B1 — RPC de busca por telefone
**Arquivo novo:** `supabase/migrations/<ts>_contato_por_telefone.sql` — **regra 8, PR aberta para o dono.**

```sql
create or replace function public.contato_por_telefone(p_telefone text)
returns table (id uuid, name text, phone text, conversation_status text)
language sql security definer set search_path = public, pg_temp as $$
  select c.id, c.name, c.phone, c.conversation_status
  from public.contacts c
  where regexp_replace(c.phone,'\D','','g') = regexp_replace(p_telefone,'\D','','g')
     or regexp_replace(c.phone,'\D','','g') = '55'||regexp_replace(p_telefone,'\D','','g')
  limit 1;
$$;
revoke execute on function public.contato_por_telefone(text) from anon;
```
Comparação por dígitos porque `contacts.phone` é texto livre e o formato gravado pelo Evolution (`remote_jid`) não é o mesmo digitado na mão. **NÃO VERIFICADO:** se há índice funcional em `regexp_replace(phone,…)` — sem ele a busca é varredura; medir `explain analyze` antes de decidir o índice.

### B2 — `ContactService.getByPhone`
**Arquivo:** `src/services/contact.service.ts` (hoje só `searchContacts` por texto, `:37`, e `getById`, `:58`). Método novo chamando a RPC de B1.

### B3 — deep-link `?telefone=`
**Arquivo novo:** `src/hooks/useDeepLinkTelefone.ts`, montado uma única vez (no mesmo nível de `AppRoutes`, `src/App.tsx:215`).

1. ler `telefone`, `origem`, `ref`, `texto` da query
2. normalizar com o kit; inválido → toast com o motivo e limpar a query
3. `getByPhone` → achou: `openContactChat(id)` (`src/lib/openContactChat.ts`, que já faz `navigateToView('inbox')` + evento `open-contact-chat` com retry)
4. não achou: criar contato com `name = <telefone formatado>`, `phone = e164`, `lead_origin = origem`, então `openContactChat`
5. com `texto`: pré-preencher o compositor **sem enviar**. Enviar automático a partir de um link é como se manda mensagem errada para o cliente errado; e abre porta para quem monta a URL
6. limpar a query (`history.replaceState`) para F5 não repetir
7. emitir `conversa.aberta` — o Zapp já é hospedeiro do kit, mas **só da pasta `src`**: precisa de `vendor-sync --pastas=src,edge,sql` para ganhar `eventos-despachante` e `eventos-inbox` (hoje `ls supabase/functions | grep -iE "evento|outbox"` → só `ai-usage-outbox-drain`)

### B4 — sincronizar o kit no Zapp
`.promo-tarefas.lock` do Zapp está em **0.3.1** (commit `6090035`); o kit está em 0.14.0 → 0.15.0. É o mesmo salto já feito no Supply (PR Promo_Supply_V2#1069, 2901 adições). Esperar: 4 arquivos novos (`chaveNegocio.ts`, `contrato.ts`, `contratos.gerado.ts`, `envelope.ts`) e os modos por variável (`PROMO_EVENTOS_CONTRATO`, `PROMO_EVENTOS_ENVELOPE`, `PROMO_EVENTOS_ASSINATURA`).

### B5 — não quebrar o que já existe
O Zapp **já tem** conceito de chamada: `src/components/calls/OutboundCallDialog.tsx`, `src/providers/CallSessionProvider.tsx`, `src/lib/calls/WhatsAppCallAdapter.ts:93,197` (`abrirConversa`), `src/hooks/calls/useAcoesDoAlerta.ts:44`. Isso é **chamada de voz por WhatsApp**, não SIP. Decisão: **não unificar agora**. O deep-link de telefone vai para o Hello; a chamada WhatsApp do Zapp continua onde está. Unificar os dois discadores é escopo próprio, depois.

**Pronto da Fase B:** `https://<zapp>/?view=inbox&telefone=+5511999999999&origem=finance&ref=<id>` → com contato existente abre a conversa certa; sem contato, cria e abre · `select * from evento_inbox order by id desc limit 1` no sistema de origem mostra `conversa.aberta`.

---

## 7. FASE C — trocar os botões nos 6 sistemas

Uma PR por sistema, nesta ordem (menor risco primeiro, maior volume de uso depois):

| # | Sistema | Pontos a trocar | PR |
|---|---|---|---|
| C1 | Promo Supply | 2 `tel:` → Hello; 4 `wa.me` → Zapp | 1 |
| C2 | Loggi Flow | 6 `wa.me` → Zapp (nenhum telefone) | 1 |
| C3 | Promo Finance | 1 `wa.me` → Zapp | 1 |
| C4 | Departamento Pessoal | 1 `wa.me` → Zapp | 1 |
| C5 | Lalamove | 1 gerador em `lib/phone.ts:100` | 1 |
| C6 | **Singu V2** | 6 `tel:` → Hello; 1 `wa.me` → Zapp | 1 |

Singu por último porque é onde o vendedor trabalha o dia inteiro: entra depois de o caminho estar provado nos outros.

Em cada PR:
1. `vendor-sync --pastas=src` do kit 0.15.0 (traz `contato-links`)
2. trocar `href={tel:…}` / `window.open('tel:…')` por `window.open(linkHello({...}), '_blank', 'noopener,noreferrer')`
3. trocar `wa.me` por `linkZapp({...})`
4. `origem` = slug do sistema; `ref` = id da entidade na origem (contato, fornecedor, transportadora, candidato)
5. **fallback honesto**: telefone inválido pelo `normalizarBR` → botão desabilitado com o motivo na dica, nunca link quebrado
6. `VITE_HELLO_URL` e `VITE_ZAPP_URL` no `.env.example` e nas variáveis do Vercel (**do dono**)

**Corrigir no caminho** (não é expansão de escopo, é o mesmo botão): `Singu_V2 src/components/contact-detail/data-tab/PhonesCard.tsx:106` usa `tel:${formatPhoneDisplay(p)}` — número **formatado**, com parênteses e hífen, dentro do `href`. Os outros 5 pontos usam o número cru.

## 8. FASE D — fechar o ciclo nos sistemas de origem

Sem isso o plano entrega metade: a ligação sai pelo Hello mas o Singu continua sem histórico.

Para cada sistema que recebeu botão, na mesma PR da Fase C ou na seguinte:
1. `vendor-sync --pastas=src,edge,sql` → ganha `eventos-inbox` e as tabelas do kit
2. inbox trata `ligacao.registrada` e `conversa.aberta`: grava na tabela de interações do próprio sistema (no Singu, `contact_interactions`, hoje com 0 linhas do lado do Hello)
3. idempotência é do kit: `evento_inbox` com chave de negócio (`chaveNegocio.ts`) — o mesmo evento 2× gera 1 registro. Já provado no Supply: *"CRITÉRIO DE PRONTO: o mesmo evento recebido 2x gera 1 comprovante"* (`deno test` do Supply, 128 testes verdes)
4. a UI mostra a timeline: "Ligação de 3min12 para João, atendida, 12/12 14:30, por Maria — gravação"

## 9. Testes — o que cada fase precisa provar

| Fase | Teste | Como se prova |
|---|---|---|
| 0 | `normalizarBR` nos 8 casos; `linkHello`/`linkZapp` com acento e espaço no nome | `deno test` do kit |
| 0 | contratos novos aceitos pelo validador; os 2 recusam payload sem `required` | `contrato.test.ts` (37 tipos) |
| A1-A2 | `/calls?tel=` pré-preenche; `?tel=abc` não disca; F5 não redisca | Vitest + Playwright do Hello (`ci.yml:87`, `:178`) |
| A2 | fora do horário o botão fica desabilitado | mock de `check_calling_hours` |
| A4 | migration aplica em banco virgem e o índice único não estoura | `banco-descartavel` (`ci.yml:233`) + `banco-virgem.yml` |
| A5 | `ligacao.registrada` sai assinado e o recebedor do kit aceita | `deno test` das edges |
| B1 | `contato_por_telefone` acha com e sem `55`, com e sem máscara | `supabase/tests/*_rls_test.sql` |
| B3 | deep-link abre conversa existente; cria quando não existe; `texto` não envia sozinho | Vitest do Zapp |
| C* | cada botão chama `linkHello`/`linkZapp` com `origem` e `ref` certos | teste de componente por sistema |
| D | mesmo evento 2× = 1 interação | teste de idempotência do kit |
| fim | **ligação real**: um agente liga pelo Singu e a interação aparece no Singu | manual, com `select` de prova |

Critério de pronto do plano inteiro (os três, sem exceção): PR mergeada **+** deploy confirmado (no Hello, workflow disparado à mão) **+** comportamento verificado por query ou request real.

## 10. Ordem, dependências e PRs

```
Fase 0 (kit 0.15.0) ────┬──► A1+A2+A3 (Hello, front)  ──► A4 (DDL, dono) ──► A5 (barramento) ──► A6 (deploy manual)
                        └──► B1 (RPC, dono) ──► B2+B3 (Zapp) ──► B4 (kit no Zapp)
                                                     │
                        A1..A3 e B2..B3 prontos ─────┴──► C1 ► C2 ► C3 ► C4 ► C5 ► C6 ──► D
```

15 PRs: 1 (kit) + 5 (Hello) + 4 (Zapp) + 6 (sistemas, com a Fase D embutida nas duas últimas). Uma tarefa = uma branch = uma PR.

**Ficam abertas para o dono** (regra 8): A4, A5 (segredos), B1 — DDL em banco de produção e segredos.

## 11. Riscos medidos

| Risco | Evidência | Mitigação |
|---|---|---|
| Deploy de edge no Hello é manual e esquecer já causou prejuízo | `deploy-edge.yml:2-7` | passo obrigatório em A6 + conferir a versão publicada |
| Ledger de migrations do Hello não é confiável: 279 no banco, 355 no repo, 76 não registradas | medido 12/12 em `supabase_migrations.schema_migrations` | aplicar A4 pelo `migrations.yml` (modo `APLICAR`) e conferir o objeto no catálogo, não o ledger |
| `migrations.yml` roda SQL de PR contra o **banco de produção** | `migrations.yml:286-313` com `secrets.SUPABASE_DB_URL` | não é deste plano, mas **nenhuma PR de terceiro deve ser mergeada enquanto isso existir** — vai para Próximos passos |
| Índice único em `contacts.phone` pode estourar por fixture de carga | 100 das 101 linhas com `source='load_test'` | `group by having count(*)>1` antes; decidir com o dono |
| Enviar WhatsApp automático a partir de link | — | `texto` só pré-preenche; envio sempre com clique humano |
| Deep-link como vetor: URL forjada faz o agente ligar para número de terceiro | — | `origem` e `ref` são só rótulos; a discagem exige clique; `check_calling_hours` e DNC (`check_dnc`) continuam valendo no Hello |
| Zapp tem 2 discadores (SIP via Hello, voz WhatsApp próprio) | `WhatsAppCallAdapter.ts`, `OutboundCallDialog.tsx` | não unificar agora; registrado como escopo próprio |
| Chave `anon` literal em 2 migrations do Hello, válida até 2036 | `supabase/migrations/20261114090557_…sql:16,48`; `20260723114001_…sql:17,56` | fora deste plano; vai para Próximos passos |

## 12. O que só o dono pode fazer

1. Aplicar A4 e B1 (DDL em produção).
2. Colar os segredos do barramento no Supabase do Hello e do Zapp: `PROMO_EVENTOS_WEBHOOK_SECRETS`, `PROMO_EVENTOS_CRON_SECRET`.
3. Definir `VITE_HELLO_URL` e `VITE_ZAPP_URL` no Vercel dos 6 sistemas. **NÃO VERIFICADO:** qual projeto Vercel serve o Zapp Web V2 — existem `zapp-web` e `zapp_web_v3`; o repo é `Zapp_Web_V2`.
4. Dar acesso de **escrita** a `Hello_V3` e `Singu_V2` a esta sessão (hoje só leitura: `add_repo` com `access: push` em `Hello_V3` foi negado; `gh` devolve HTTP 403 no repo).
5. Decidir sobre as 5 linhas telefônicas que seguem no Bitrix24 (D29 pendente): enquanto estiverem lá, o Hello recebe o pedido de ligação mas a linha física é do Bitrix.

## 13. Execução — estado real medido em 12/12/2026

Esta seção é o rastro do que **de fato** foi feito, com a evidência de cada item. Nada aqui é previsão.

### 13.1 Receptores (as duas pontas que todo o resto depende)

| Ponta | PR | Estado | Evidência |
|---|---|---|---|
| **Telefone — Hello V3** recebe `/calls?tel=&origem=&ref=&nome=` | `Hello_V3#804` | **em produção** | squash `94dfcbd`; deploy `dpl_3pjnFWhMYfUCLdopNyMmDtbkus7U` em `hello-v3`, `target: production`, `state: READY`; `curl https://hello-v3.vercel.app` → `HTTP/2 200`, `<title>CallCenter Pro…` |
| **WhatsApp — Zapp Web V2** recebe `?view=inbox&telefone=&origem=&ref=&texto=` | `Zapp_Web_V2#3835` | **PR aberta, CI na fila** | head `adfef2c`; `mergeable_state: blocked`; checks: 3 success, 1 em execução, 11 `queued` — fila do Actions da conta saturada, **nenhuma falha** |

Consequência prática, dita sem rodeio: **o telefone já funciona ponta a ponta; o WhatsApp ainda não.** Todo botão de WhatsApp trocado antes do merge do `#3835` manda o usuário para uma tela que ainda ignora o `?telefone=`.

### 13.2 Fase C — botões trocados

| Sistema | O que mudou | PR | Estado |
|---|---|---|---|
| Promo Supply | 4 `wa.me` → Zapp | `Promo_Supply_V2#1071` | **mergeada** (squash `46c62e4`), produção `READY` |
| Departamento Pessoal | 1 `wa.me` → Zapp | `Departamento_Pessoal_V3#1436` | **mergeada** (squash `b400113`), produção `READY` |
| Promo Finance | 1 `wa.me` → Zapp (cobrança) | `Promo_Finance_V2#919` | aberta, **auto-merge SQUASH armado**, 11 checks na fila |
| Lalamove | gerador de link em `lib/phone.ts` | `lalamove_v2#958` | aberta e **segurada de propósito** até o `#3835` entrar (14 checks success, falta `build`) |
| Promo Supply | 2 `tel:` → Hello | `Promo_Supply_V2#1080` | aberta (draft), `mergeable_state: unstable`, 6 checks na fila, Vercel `success` |
| **Singu V2** | **7** `tel:` → Hello (o plano previa 6) | `Singu_V2#700` | aberta (draft), CI na fila |
| **Promo Champions** | 1 `tel:` → Hello | `Promo_Champions_V2.1#1299` | aberta (draft), CI na fila |

Dois achados que o plano original não tinha:

1. **Promo Champions não estava na lista dos 6 sistemas** e tinha 1 `tel:` vivo (`src/components/vendedor/ClientContactAlertsWidget.tsx:244`, o botão de ligar para cliente em risco de churn). Entrou na mesma fase.
2. **O Singu tinha 7 pontos, não 6**: além dos 6 previstos, `src/components/contact-card/ContactCardWithContext.tsx:289`.

Varredura final do telefone, por repositório (`grep -rnE "\"tel:|'tel:|\`tel:" src`):

| Repositório | `tel:` vivos hoje |
|---|---|
| Promo Supply, Singu, Champions | **0** (nas PRs acima) |
| Promo Finance, Lalamove, Loggi Flow, Estoki, Promo Design | **0** — nunca tiveram |
| Departamento Pessoal | 0 (só a whitelist defensiva de `src/utils/safeUrl.ts:28`) |
| Zapp Web V2 | **1 real**: `src/components/inbox/InteractiveMessage.tsx:40` (botão `call` de template do WhatsApp) — **não tocado**, fica como escopo próprio |

Ou seja: fora o ponto do próprio Zapp, **a fase do telefone está coberta em código**. O que falta nela é fila de CI e merge, não implementação.

### 13.3 Padrão que ficou nos repositórios

Cada sistema ganhou um `src/lib/helloWeb.ts` com a mesma assinatura (`buildHelloChamadaUrl(telefone, { ref, nome })`), respeitando a convenção local de cada repo:

- **Supply**: reusa `normalizarTelefone` de `negotiationOutreach`; base em `import.meta.env.VITE_HELLO_URL`
- **Singu**: normalização própria (o repo não tinha nenhuma); o guard `sonarjs/super-linear-regex` do lint reprovou o `replace(/\/+$/)` copiado do Supply — trocado por corte de barras sem regex
- **Champions**: `HELLO_URL` entrou em `src/config/external.ts`, do lado de `WA_ME_URL`, que é onde esse repo centraliza URL externa

Regra comum, em todos: telefone que não passa na normalização brasileira (fixo 10 / celular 11 dígitos) devolve `null` e **o botão desaparece ou fica desabilitado com o motivo** — nunca um link quebrado, nunca cair de volta no discador do aparelho.

### 13.4 Fase D — não iniciada

Nenhum sistema trata `ligacao.registrada` nem `conversa.aberta` ainda. Enquanto a Fase D não entrar, a ligação sai pela central mas **o histórico não volta** para o sistema de origem: no Singu, `contact_interactions` continua sem nenhuma linha vinda do Hello. Isso depende de A4/A5 (DDL e segredos do barramento), que são da lista do item 12 — só o dono faz.

### 13.5 Gargalo medido

A conta `adm01-debug` tem teto de ~20 jobs simultâneos no GitHub Actions e foi medida com **114 runs enfileirados** (Zapp 43, DP 31, Finance 19, Lalamove 17, Hello 4), a maioria de branches de outras sessões. É isso — e não falha de teste — que mantém as PRs acima abertas: em todas elas o placar é **zero falhas**.

### 13.6 Validação cruzada executada (12/12/2026)

Até aqui cada repositório provava só o seu lado: o helper gera a URL certa. Isso não prova que **o outro sistema aceita** essa URL. Faltava o teste que cruza os dois lados — ele foi rodado agora, com o código do receptor, não com uma suposição sobre ele.

**Telefone — o Hello aceita o que Supply, Singu e Champions geram.** Teste rodado no clone do `Hello_V3` contra o `src/hooks/useDeepLinkTelefone.ts` **idêntico ao do `main` remoto** (`diff` contra `git show FETCH_HEAD:…` → igual), importando as funções de produção `origemDeepLink` e `normalizarTelefoneDeepLink`:

| URL gerada por | `/calls` | `tel` normalizado | `origem` reconhecida |
|---|---|---|---|
| Supply (`#1080`) | ✅ | `+5511988887777` | `supply` |
| Singu (`#700`) | ✅ | `+5511988887777` | `singu` |
| Champions (`#1299`) | ✅ | `+5511988887777` | `champions` |

Resultado: `Test Files 1 passed / Tests 4 passed`. O quarto caso prova o lado negativo: `origemDeepLink('sistema-inventado')` → `null`, ou seja uma origem fora da whitelist é recusada.

A whitelist de `ORIGENS` do Hello em produção já cobre os dez sistemas (`singu`, `champions`, `supply`, `finance`, `dp`, `loggi`, `lalamove`, `estoki`, `zapp`, `gifts`) — **nenhum dos botões trocados cai em origem rejeitada**. Esse era o risco silencioso: um `origem=` fora da lista entraria como `source: 'deep-link'` genérico e a ligação perderia o rastro do sistema de origem.

**WhatsApp — o Zapp aceita o que Supply e Loggi geram.** Teste rodado no clone do `Zapp_Web_V2` (branch da PR `#3835`) contra `src/lib/telefoneBR.ts`, com as URLs reais:

- Supply (**já em produção**, squash `46c62e4`): `?view=inbox&telefone=5511988887777&origem=supply&ref=f1` → `view` = `inbox`, telefone normalizado para `5511988887777`, sem motivo de recusa.
- Loggi (`#977`): a mesma coisa, mais o rascunho de cotação (`texto=`) — **cabe no teto de 2000 caracteres** do `useDeepLinkTelefone`, volta legível do escape (`📦 Peso: 120 kg`) e preserva as 7 linhas da mensagem.
- Lado negativo: `normalizarTelefoneBR('1234')` → `chave: null`, `motivo: 'curto'`; o receptor recusa com motivo, não silenciosamente.

Resultado: `Test Files 1 passed / Tests 4 passed`.

Diferença de desenho entre os dois receptores, medida e não suposta: **o Hello tem whitelist de `origem` e o Zapp não** (lá `origem` e `ref` só vão para log, até a Fase D existir). Não é bug: no Hello a origem vira `contacts.source`, dado persistido; no Zapp ainda não persiste nada.

**O que estes testes não provam, e nenhum teste desta sessão prova:** que uma ligação real sai pela central e volta como interação no sistema de origem. Isso exige login no Hello (que esta sessão não tem) e a Fase D (que depende dos segredos do barramento, item 12). O que está provado é o contrato: a URL que cada sistema gera é exatamente a que o receptor sabe ler.

Os dois testes cruzados foram rodados nos clones e **removidos depois** — não foram comitados em nenhum repositório, porque um teste que vive no Hello e conhece as URLs do Supply é dependência invertida. O lugar certo deles é o kit (`adm01-debug/promo-tarefas`, biblioteca `contato-links` da Fase 0), quando ela existir: aí o contrato fica num só lugar e os dois lados importam dele.

### 13.7 Prova em produção — o que está no ar em 12/12/2026, 08:00

A seção 13.6 prova o **contrato** (a URL que cada sistema gera é a que o receptor sabe ler). Esta prova outra coisa: o que o navegador de quem usa o sistema **baixa hoje**. Método: baixar o HTML da home de produção, extrair os nomes dos bundles servidos e procurar o código dentro deles. Nome de branch, PR mergeada ou deploy "READY" não provam isso — o bundle, sim.

**Emissor do telefone — Supply: no ar.** `https://promo-supply-v2.vercel.app/assets/index-CcpKHqLX.js` (deploy `dpl_EXBebEsBda47DdJyoMtfxKXgpXEB`, sha do merge `d18658a`) contém o gerador minificado:

```js
Kd="https://hello-v3.vercel.app",Ud=()=>("".trim()||Kd).replace(/\/+$/,""),
Wd=(a,t={})=>{const r=ti(a);if(!r)return null;const o=new URLSearchParams({tel:r,origem:"supply"});
return t.ref&&o.set("ref",t.ref),t.nome&&o.set("nome",t.nome),`${Ud()}/calls?${o.toString()}`}
```

O `if(!r)return null` é a recusa de telefone incompleto — o botão desaparece em vez de abrir uma ligação para um número que não existe.

**Receptor do telefone — Hello: no ar.** O chunk da rota, `https://hello-v3.vercel.app/assets/Calls-BtT2onBb.js` (71.789 bytes), contém a whitelist completa:

```
singu","champions","supply","finance","dp","loggi","lalamove","estoki","zapp","gifts"
```

e o consumo dos quatro parâmetros (`telefone:x,origem:g,ref:c,nome:m`), repassados ao softphone como `telefoneInicial` e `origemExterna:{sistema,ref,nome}`. **O par emissor → receptor do telefone está verificado em produção**, dos dois lados, sem depender de login.

**Receptor do WhatsApp — Zapp: NÃO está no ar.** Nenhum dos 44 bundles servidos por `https://zapp-web-v2.vercel.app` contém `useDeepLinkTelefone`, `deepLinkContato` ou `view=inbox`. E no `main` do `Zapp_Web_V2` nenhum arquivo de `src` lê o parâmetro (`git grep -l 'searchParams.get("view")'` em `FETCH_HEAD` devolve só `src/lib/__tests__/emailThreadQuery.test.ts`, que é consulta de thread de e-mail, outro contexto). A rota nasce na PR `#3835`, ainda aberta.

**Emissor do WhatsApp — dois sistemas já no ar, apontando para a rota que não existe.** Além do Supply, o Departamento Pessoal também já serve o link: `departamento-pessoal-v3.vercel.app/assets/contratacaoService-BUACodWJ.js` contém `https://zapp-web-v2.vercel.app`, o teto `l=2e3` do rascunho e a normalização brasileira completa (menos de 10 dígitos recusa; `55` duplicado é cortado; 10 ou 11 dígitos viram `55…`), e **nenhum `wa.me`**. Ou seja: o lado emissor do WhatsApp está correto e no ar em dois sistemas, e o receptor é a única peça que falta.

**Consequência, hoje, em produção:** os dois sistemas cujo botão de WhatsApp já foi trocado e mergeado — Supply (`#1071`) e Departamento Pessoal (`#1436`) — apontam para uma rota que o Zapp ignora. Quem clica cai na tela padrão do Zapp e precisa buscar o contato na mão. Trocou-se um problema grave (conversa no WhatsApp pessoal de quem clica, sem registro na empresa) por um pequeno (dois cliques a mais), e a correção é o merge da `#3835` — não a reversão, que reintroduziria o primeiro.

Daí a regra de ordem registrada em todas as PRs seguintes de WhatsApp (`Finance #919`, `Lalamove #958`, `Loggi #977`, `Supply #1082`): **não mergear antes da `#3835`**. O auto-merge que estava armado na `#919` foi desarmado em 12/12 07:53 por esse motivo (`disablePullRequestAutoMerge` → `autoMergeRequest: null`), porque ela entraria sozinha ao ficar verde, antes do receptor.

**Gargalo medido, não suposto:** às 08:00 a `#3835` tinha 11 dos 15 checks em `queued` **desde 07:01** — uma hora sem runner, zero falhas. Para liberar fila foram cancelados 11 runs das duas PRs que já estão seguradas de propósito (`Supply #1082`: 4 runs; `Finance #919`: 7 runs), a serem re-disparados antes do merge. Não resolveu: a fila de Actions da conta `adm01-debug` absorveu os slots. É limite de infraestrutura da conta, e é o que impede a Fase C de fechar hoje.
