/**
 * Conferência de assinatura que entende os DOIS dialetos do ecossistema.
 *
 * Proposta de implementação para `promo-tarefas/edge/_shared/promo-tarefas/assinatura.ts`
 * (kit RB-004). Não substitui `conferirAssinatura`: acrescenta uma função que
 * aceita, além do dialeto do kit, o dialeto que já roda em produção hoje.
 *
 *   dialeto 'kit'   → `x-webhook-signature: sha256=<hmac(segredo, `${ts}.${corpo}`)>`
 *                     + `x-timestamp: <epoch>` dentro da janela (Singu / kit RB-004)
 *   dialeto 'corpo' → `x-webhook-signature: sha256=<hmac(segredo, corpo)>` ou o hex cru,
 *                     sem carimbo (Champions, Gifts, Design, Estoki, Fast, Finance)
 *
 * Regras:
 *  - fail-closed: sem segredo configurado, recusa (nunca passa adiante).
 *  - veio carimbo → só o dialeto do kit vale. Assinatura de corpo não é aceita como
 *    alternativa, senão bastaria mandar o carimbo junto para burlar a janela.
 *  - não veio carimbo → modo 'transicao' aceita o dialeto de corpo; modo 'estrito'
 *    recusa com motivo `carimbo_exigido`. O receptor sobe em 'transicao', os emissores
 *    passam a carimbar, e aí o receptor vira 'estrito' sem precisar de nova versão.
 *  - vários segredos = rotação sem parada; o primeiro é o atual.
 *  - comparação em tempo constante, sempre sobre a assinatura normalizada.
 *
 * Só WebCrypto: roda igual no Deno (edge) e no Node 20+. Sem rede, sem banco.
 */

export const JANELA_SEGUNDOS = 300;
export const CABECALHO_ASSINATURA = 'x-webhook-signature';
export const CABECALHO_TIMESTAMP = 'x-timestamp';

const codificador = new TextEncoder();

async function hmacHex(segredo: string, mensagem: string): Promise<string> {
  const chave = await crypto.subtle.importKey(
    'raw',
    codificador.encode(segredo),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign'],
  );
  const assinatura = await crypto.subtle.sign('HMAC', chave, codificador.encode(mensagem));
  return [...new Uint8Array(assinatura)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

/** Assinatura no dialeto do kit (carimbo entra na conta). */
export async function assinarComCarimbo(segredo: string, timestamp: string, corpo: string): Promise<string> {
  return `sha256=${await hmacHex(segredo, `${timestamp}.${corpo}`)}`;
}

/** Assinatura no dialeto que já roda hoje (só o corpo). */
export async function assinarCorpo(segredo: string, corpo: string): Promise<string> {
  return `sha256=${await hmacHex(segredo, corpo)}`;
}

function iguaisEmTempoConstante(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diferenca = 0;
  for (let i = 0; i < a.length; i++) diferenca |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diferenca === 0;
}

/** Tira o prefixo `sha256=` (opcional) e normaliza para hex minúsculo. */
function normalizar(assinatura: string): string | null {
  const limpa = assinatura.trim().toLowerCase().replace(/^sha256=/, '');
  return /^[0-9a-f]{64}$/.test(limpa) ? limpa : null;
}

export type Dialeto = 'kit' | 'corpo';
export type ModoCompatibilidade = 'transicao' | 'estrito';

export type MotivoCompativel =
  | 'sem_segredo'
  | 'sem_assinatura'
  | 'carimbo_invalido'
  | 'carimbo_exigido'
  | 'fora_da_janela'
  | 'assinatura_invalida';

export type ResultadoCompativel =
  | { ok: true; dialeto: Dialeto }
  | { ok: false; motivo: MotivoCompativel };

export async function conferirAssinaturaCompativel(opts: {
  segredos: string[];
  assinatura: string | null | undefined;
  timestamp: string | null | undefined;
  corpo: string;
  modo?: ModoCompatibilidade;
  agoraMs?: number;
  janelaSegundos?: number;
}): Promise<ResultadoCompativel> {
  const segredos = opts.segredos.filter((s) => s.length > 0);
  if (segredos.length === 0) return { ok: false, motivo: 'sem_segredo' };

  if (!opts.assinatura) return { ok: false, motivo: 'sem_assinatura' };
  const recebida = normalizar(opts.assinatura);
  if (!recebida) return { ok: false, motivo: 'assinatura_invalida' };

  const carimbo = opts.timestamp?.trim();

  if (carimbo) {
    if (!/^\d{9,11}$/.test(carimbo)) return { ok: false, motivo: 'carimbo_invalido' };
    const agora = Math.floor((opts.agoraMs ?? Date.now()) / 1000);
    if (Math.abs(agora - Number(carimbo)) > (opts.janelaSegundos ?? JANELA_SEGUNDOS)) {
      return { ok: false, motivo: 'fora_da_janela' };
    }
    for (const segredo of segredos) {
      const esperada = normalizar(await assinarComCarimbo(segredo, carimbo, opts.corpo))!;
      if (iguaisEmTempoConstante(recebida, esperada)) return { ok: true, dialeto: 'kit' };
    }
    return { ok: false, motivo: 'assinatura_invalida' };
  }

  if ((opts.modo ?? 'transicao') === 'estrito') return { ok: false, motivo: 'carimbo_exigido' };

  for (const segredo of segredos) {
    const esperada = normalizar(await assinarCorpo(segredo, opts.corpo))!;
    if (iguaisEmTempoConstante(recebida, esperada)) return { ok: true, dialeto: 'corpo' };
  }
  return { ok: false, motivo: 'assinatura_invalida' };
}

/** Segredos da variável de ambiente (separados por vírgula; o 1º é o atual). */
export function lerSegredos(valor: string | undefined | null): string[] {
  return (valor ?? '').split(',').map((s) => s.trim()).filter(Boolean);
}
