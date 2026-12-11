/**
 * Prova, rodando, que `conferirAssinaturaCompativel` aceita os eventos dos DOIS
 * dialetos — usando os módulos reais de cada lado para produzir as assinaturas —
 * e continua recusando corpo alterado, carimbo fora da janela, falta de segredo
 * e o rebaixamento de janela quando o receptor está em modo estrito.
 *
 * Como rodar: ver LEIAME.md deste diretório (precisa de kit-assinatura.ts e
 * champions-webhook-auth.ts buscados na origem, mais Node 20+).
 *
 * Nenhum segredo real: segredo de teste, sem rede e sem banco.
 */
import {
  conferirAssinaturaCompativel,
  assinarCorpo,
  lerSegredos,
} from './conferir-compativel.ts';
import { assinar as assinarKit } from './kit-assinatura.ts';
import { hmacSha256Hex } from './champions-webhook-auth.ts';

const SEGREDO = 'segredo-de-teste-nao-usar-em-producao';
const SEGREDO_NOVO = 'segredo-de-teste-apos-rotacao';
const CORPO = JSON.stringify({
  event: 'empresa.criada',
  correlation_key: 'singu_empresa_id:42',
  payload: { singu_empresa_id: 42, nome: 'Cliente Exemplo' },
});
const AGORA_MS = 1_765_000_000_000; // carimbo fixo: o teste não depende do relógio
const CARIMBO = String(Math.floor(AGORA_MS / 1000));

let falhas = 0;
function checa(nome: string, passou: boolean, detalhe: string) {
  if (!passou) falhas++;
  console.log(`${passou ? 'OK  ' : 'FALHA'} | ${nome} | ${detalhe}`);
}

// 1. Evento do kit (assinado pelo módulo real do kit) é aceito.
const assinaturaKit = await assinarKit(SEGREDO, CARIMBO, CORPO);
const r1 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: CARIMBO, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('aceita evento do kit (Singu)', r1.ok && r1.dialeto === 'kit', JSON.stringify(r1));

// 2. Evento do Champions (assinado pelo módulo real do Champions) é aceito.
const assinaturaChampions = `sha256=${await hmacSha256Hex(SEGREDO, CORPO)}`;
const r2 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaChampions, timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('aceita evento do Champions/Finance', r2.ok && r2.dialeto === 'corpo', JSON.stringify(r2));

// 3. Hex cru, sem o prefixo sha256= (o receptor do Finance aceita as duas formas).
const r3 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: await hmacSha256Hex(SEGREDO, CORPO), timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('aceita hex sem prefixo', r3.ok && r3.dialeto === 'corpo', JSON.stringify(r3));

// 4. Corpo alterado depois de assinado é recusado (dialeto de corpo).
const r4 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaChampions, timestamp: null,
  corpo: CORPO.replace('"nome":"Cliente Exemplo"', '"nome":"Outro"'), agoraMs: AGORA_MS,
});
checa('recusa corpo alterado (corpo)', !r4.ok && r4.motivo === 'assinatura_invalida', JSON.stringify(r4));

// 5. Corpo alterado depois de assinado é recusado (dialeto do kit).
const r5 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: CARIMBO,
  corpo: CORPO + ' ', agoraMs: AGORA_MS,
});
checa('recusa corpo alterado (kit)', !r5.ok && r5.motivo === 'assinatura_invalida', JSON.stringify(r5));

// 6. Carimbo velho (réplica) é recusado pela janela.
const r6 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: CARIMBO, corpo: CORPO,
  agoraMs: AGORA_MS + 301_000,
});
checa('recusa carimbo fora da janela', !r6.ok && r6.motivo === 'fora_da_janela', JSON.stringify(r6));

// 7. Carimbo malformado é recusado antes de qualquer conta.
const r7 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: 'ontem', corpo: CORPO, agoraMs: AGORA_MS,
});
checa('recusa carimbo malformado', !r7.ok && r7.motivo === 'carimbo_invalido', JSON.stringify(r7));

// 8. Sem segredo configurado, recusa (fail-closed) — nem olha a assinatura.
const r8 = await conferirAssinaturaCompativel({
  segredos: lerSegredos(undefined), assinatura: assinaturaChampions, timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('fail-closed sem segredo', !r8.ok && r8.motivo === 'sem_segredo', JSON.stringify(r8));

// 9. Sem assinatura, recusa.
const r9 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: null, timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('recusa sem assinatura', !r9.ok && r9.motivo === 'sem_assinatura', JSON.stringify(r9));

// 10. Modo estrito: evento sem carimbo é recusado, evento do kit continua passando.
const r10a = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaChampions, timestamp: null, corpo: CORPO,
  modo: 'estrito', agoraMs: AGORA_MS,
});
const r10b = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: CARIMBO, corpo: CORPO,
  modo: 'estrito', agoraMs: AGORA_MS,
});
checa('modo estrito exige carimbo e mantém o kit',
  !r10a.ok && r10a.motivo === 'carimbo_exigido' && r10b.ok,
  `${JSON.stringify(r10a)} / ${JSON.stringify(r10b)}`);

// 11. Rotação: assinatura do segredo antigo passa enquanto ele está na lista.
const assinaturaAntiga = await assinarCorpo(SEGREDO, CORPO);
const r11 = await conferirAssinaturaCompativel({
  segredos: lerSegredos(`${SEGREDO_NOVO}, ${SEGREDO}`), assinatura: assinaturaAntiga,
  timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('rotação aceita o segredo anterior', r11.ok && r11.dialeto === 'corpo', JSON.stringify(r11));

// 12. Segredo errado é recusado nos dois dialetos.
const r12a = await conferirAssinaturaCompativel({
  segredos: [SEGREDO_NOVO], assinatura: assinaturaChampions, timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
const r12b = await conferirAssinaturaCompativel({
  segredos: [SEGREDO_NOVO], assinatura: assinaturaKit, timestamp: CARIMBO, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('recusa segredo errado nos dois dialetos',
  !r12a.ok && r12a.motivo === 'assinatura_invalida' && !r12b.ok && r12b.motivo === 'assinatura_invalida',
  `${JSON.stringify(r12a)} / ${JSON.stringify(r12b)}`);

// 13. Assinatura do kit com o carimbo retirado não passa como dialeto de corpo:
//     prova que o carimbo entra na conta e que não dá para rebaixar a janela.
const r13 = await conferirAssinaturaCompativel({
  segredos: [SEGREDO], assinatura: assinaturaKit, timestamp: null, corpo: CORPO, agoraMs: AGORA_MS,
});
checa('não rebaixa: assinatura do kit sem o carimbo é recusada',
  !r13.ok && r13.motivo === 'assinatura_invalida', JSON.stringify(r13));

console.log(falhas === 0
  ? `\nRESULTADO: todas as 13 verificações passaram`
  : `\nRESULTADO: ${falhas} verificação(ões) falharam`);
if (falhas > 0) process.exit(1);
