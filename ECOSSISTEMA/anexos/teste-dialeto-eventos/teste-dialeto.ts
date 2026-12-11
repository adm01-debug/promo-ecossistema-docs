// Teste de compatibilidade entre os dois dialetos de assinatura do ecossistema.
// Usa os MÓDULOS REAIS: o kit RB-004 (promo-tarefas) e o verificador do Champions.
import { assinar, conferirAssinatura } from './kit-assinatura.ts';
import { hmacSha256Hex, timingSafeEqual } from './champions-webhook-auth.ts';

const SEGREDO = 'segredo-de-teste-identico-nos-dois-lados';
const CORPO = JSON.stringify({ event: 'pedido.criado', correlation_key: 'os-1', payload: { os_id: 'abc' } });
const TS = '1796990000';
let falhas = 0;
const checa = (nome: string, ok: boolean, detalhe: string) => {
  console.log(`${ok ? 'OK  ' : 'FALHA'} | ${nome} | ${detalhe}`);
  if (!ok) falhas++;
};

// 1. As duas assinaturas, mesmo segredo e mesmo corpo, são diferentes?
const doKit = await assinar(SEGREDO, TS, CORPO);            // sha256=HMAC(`${ts}.${corpo}`)
const doChampions = await hmacSha256Hex(SEGREDO, CORPO);     // HMAC(corpo)
checa('assinaturas diferentes com o mesmo segredo', doKit.slice(7) !== doChampions,
  `kit=${doKit.slice(7, 23)}… champions=${doChampions.slice(0, 16)}…`);

// 2. Evento assinado pelo kit chegando num receptor do estilo Champions.
const esperadoPeloChampions = await hmacSha256Hex(SEGREDO, CORPO);
const recebidoDoKit = doKit.startsWith('sha256=') ? doKit.slice(7) : doKit;
const champsAceitaKit = timingSafeEqual(esperadoPeloChampions, recebidoDoKit);
checa('receptor Champions recusa evento do kit', champsAceitaKit === false,
  champsAceitaKit ? 'ACEITOU' : 'recusou (hmac_mismatch)');

// 3. Evento assinado pelo Champions chegando num receptor do kit (sem x-timestamp).
const r1 = await conferirAssinatura({ segredos: [SEGREDO], assinatura: `sha256=${doChampions}`, timestamp: null, corpo: CORPO });
checa('receptor do kit recusa evento sem carimbo', r1.ok === false, `motivo=${r1.ok ? 'aceitou' : r1.motivo}`);

// 4. Mesmo com carimbo válido, a base da conta é outra: ainda recusa.
const r2 = await conferirAssinatura({ segredos: [SEGREDO], assinatura: `sha256=${doChampions}`, timestamp: String(Math.floor(Date.now()/1000)), corpo: CORPO });
checa('receptor do kit recusa assinatura só do corpo', r2.ok === false, `motivo=${r2.ok ? 'aceitou' : r2.motivo}`);

// 5. Controle: o kit aceita o que ele mesmo assina (prova que o teste não é falso-negativo).
const agora = String(Math.floor(Date.now()/1000));
const r3 = await conferirAssinatura({ segredos: [SEGREDO], assinatura: await assinar(SEGREDO, agora, CORPO), timestamp: agora, corpo: CORPO });
checa('CONTROLE: kit aceita o próprio evento', r3.ok === true, `ok=${r3.ok}`);

// 6. Controle: o Champions aceita o que ele mesmo assina.
checa('CONTROLE: Champions aceita o próprio evento',
  timingSafeEqual(await hmacSha256Hex(SEGREDO, CORPO), doChampions), 'iguais');

console.log(falhas === 0 ? '\nRESULTADO: todas as 6 verificações passaram' : `\nRESULTADO: ${falhas} verificação(ões) falharam`);
process.exit(falhas === 0 ? 0 : 1);
