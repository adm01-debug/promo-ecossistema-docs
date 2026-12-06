# Regras de pagamento a fornecedor — consolidado (06/12/2026)

Fonte para a v1.2 (P23, P24, P32b, §4.6, §4.14, §5.13, Parte 10, fichas Finance/Supply/Singu).
Ordem de autoridade: mensagem do dono em 06/12 > regras do dono 25–26/11 (README §7/§7.3) > planos E01–E04 (26–27/11) > documentos do servidor 2024–2025.

## A. Vigentes (decididas pelo dono)

| # | Regra | Fonte |
|---|---|---|
| A1 | Quem paga é o **Finance**; o Supply só pede. Compras nunca paga sem autorização do Financeiro. | D1 (README:228), README:97 |
| A2 | Três liberações do Finance: crédito (antes de formalizar), **pagamento ao fornecedor (antes de comprar)**, faturamento (antes de despachar). | README:100 |
| A3 | **Fabricado: até 50% de sinal; saldo (50%) só depois da triagem aprovada no Estoki.** Dono reconfirmou "50/50 da fabricação" em 06/12. | RN-21 (README:328), DD-29, dono 06/12 |
| A4 | Saldo **retido** enquanto houver ocorrência de fornecedor (OCF) aberta. | RN-34 (README:311) |
| A5 | **Importadoras seguem a condição delas** (ex.: XBZ e SPOT: pagamento integral antes; XBZ só separa depois do pagamento). | RN-21; COB-C3 C3-C01..07; processos_compras 2024/2025 |
| A6 | **Homologação provisória:** até R$ 5.000, 1 compra, aval do diretor, **pagamento só na entrega**, 15 dias para homologar; provisório nunca recebe antecipado. | RN-22, D37, plano SU-38 |
| A7 | Fornecedor **não homologado** não recebe cotação nem ordem, e o Finance não paga. **Fornecedor novo é homologado pelo coordenador de compras ou pelo diretor comercial** (um dos dois aprova). | plano SU-14; dono 06/12 |
| A8 | **Sem teto de valor** por pedido, por fornecedor ou por dia (há compras de valor alto). O teto de R$ 3.000 do plano FI-07 está revogado. | dono 06/12 |
| A9 | **Quem autoriza:** até R$ 5.000 → analista financeiro (Clarkson); acima de R$ 5.000 → só a coordenadora financeira (Danila). | dono 06/12 |
| A10 | **Chave PIX:** paga-se só na chave cadastrada e validada do fornecedor; titular = CNPJ do fornecedor; troca de chave → 24 h de espera + **videochamada gravada** (Google Meet ou vídeo do WhatsApp) com o fornecedor; sem gravação guardada a chave não é liberada; gravação na ficha do fornecedor no Singu, ligada ao pagamento no Finance, guardada para sempre. Mesma checagem para favorecido e CNPJ do boleto. | dono 06/12; plano FI-06 |
| A11 | Cliente não cancela depois de `compra.criada`; exceção só com o coordenador comercial; sinal vira nota de crédito. | RN-11; plano FI-57 |
| A12 | Perda na gravação até 2%; acima, o gravador (interno ou terceiro) repõe ou abate. Compra com +2% (vidro/porcelana +3%), também com gravadora externa (LTP pediu 15–20%: recusado). | RN-13; dono 06/12 |

## B. Dos planos (26–27/11), coerentes com A — entram como regra-alvo

| # | Regra | Fonte |
|---|---|---|
| B1 | Um pedido de pagamento por compra, com todas as parcelas e o gatilho de cada uma (entrada; saldo após triagem aprovada; liso sem triagem: recebimento conferido; gravação externa: liberada a coleta). Nunca duas contas para a mesma parcela. Prioridade Urgente/Diário, empresa pagadora, banco pagador, centro de custo. | FI-10/FI-11, SU-23/SU-27 |
| B2 | **Quem envia o comprovante ao fornecedor é o Compras (Supply), uma vez só, pelo Zapp/canal do cadastro — é o Compras que mantém o contato com o fornecedor.** O Finance paga, anexa o comprovante e avisa "pago" ao Supply; o Finance não envia ao fornecedor. O plano FI-15/SU-28 (Finance envia) está **revogado** pelo dono em 06/12. | dono 06/12 (revoga FI-15, SU-28) |
| B3 | Pagamento manual só fecha com comprovante; falha fica "não realizado" com motivo padronizado; trava contra PIX/boleto em dobro. | FI-12/13/29 |
| B4 | Recusa de pagamento exige motivo e avisa quem pediu; sem aprovação o sistema não deixa marcar "pago". | FI-07/FI-08 (sem o teto de R$ 3.000) |
| B5 | Prazo de produção conta do aceite do fornecedor; pago antes → acompanhamento abre na confirmação do pagamento. | SU-18/SU-28 |
| B6 | Fornecedor que exige pagamento da mesma empresa que comprou (ex.: SPOT) → Supply registra a empresa compradora e o Finance paga por ela. | COB-C5 (P23) |
| B7 | Crédito com fornecedor: devolução aceita vira saldo a favor da Promo, abatido na próxima ordem daquele fornecedor. | FI-63; Bitrix SPA 1752 |

## C. Pendentes para o dono

| # | Ponto | Recomendação |
|---|---|---|
| C1 | ✅ **DECIDIDO 06/12 (DD-48): depois da triagem aprovada.** **Momento do 2º pagamento do fabricado:** documento de Compras 2024/2025 diz "50% no fim da fabricação"; a RN-21 (26/11) diz "após triagem aprovada". | Manter RN-21 (pagar após triagem aprovada); o "fim da fabricação" vira divergência histórica. |
| C2 | **RD Bonés** é paga por planilha/fatura mensal, fora do sinal/saldo por pedido. | Manter como exceção: fornecedor marcado "faturamento mensal"; Finance paga a fatura conferida contra pedidos e triagem. |
| C3 | Na troca de chave, o fornecedor pode estar pago antes das 24 h se a videochamada gravada acontecer antes? | Não: as duas travas valem juntas. |

## D. Estado no código (06/12)

- `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` (`transferir_pix`): a chave PIX vem digitada na requisição; não compara com o cadastro do fornecedor, não confere titular/CNPJ, sem espera de 24 h, sem alçada. Só tem trava de duplicidade por idempotência. **[A CONSTRUIR]** para A8–A10, B3–B4.
- `Promo_Supply_V2` tem Matriz de Alçada (`approval_rules`, migration `20261128200000_alcada_auto_aprovacao_configuravel.sql`) para **solicitação de compra**, não para pagamento. **[PARCIAL]**.
- `Singu_V2`: a tabela `pix_accounts` **existe** (`supabase/migrations/20260319185913_create_pix_accounts_table.sql`), sem histórico de troca, espera de 24 h nem gravação da videochamada **[PARCIAL]**; pela DD-120 a chave e a validação têm dono = Singu, reaproveitando a `pix_accounts` (RB-015, em andamento na Singu [#569](https://github.com/adm01-debug/Singu_V2/pull/569), aberta). A leitura antiga ("nenhuma tabela") foi corrigida na revisão de 06/12/2026.
- **Em andamento (conferido com `gh` em 06/12/2026 23:32 UTC):** Finance [#772](https://github.com/adm01-debug/Promo_Finance_V2/pull/772) (aberta, migration para o dono) faz `transferir_pix` pagar só a chave validada, com 24 h, titular = CNPJ e alçada por papel (A8–A10, B4); Supply [#865](https://github.com/adm01-debug/Promo_Supply_V2/pull/865) (Supply só pede, A1) e Finance [#777](https://github.com/adm01-debug/Promo_Finance_V2/pull/777) (conta a pagar por parcela com gatilho, B1), ambas abertas. Os papéis da alçada (analista financeiro = Clarkson, coordenadora financeira = Danila) estão na DD-121.
