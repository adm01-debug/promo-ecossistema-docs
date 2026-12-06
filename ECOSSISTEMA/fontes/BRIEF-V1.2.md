# BRIEF — edição da v1.2 do Manual do Ecossistema (06/12/2026)

Leia antes: `BRIEF-V1.1.md` (regras de edição, 5 marcas, PT-BR para não-dev, diff mínimo, evidência arquivo:linha, sem segredo, pessoas só nome + cargo). Fonte que você edita: `~/projetos/_tmp/claude/manual/capitulos/` — **só os arquivos do seu ID** (abaixo). Não mexa em capítulo de outro editor; se um achado seu pertence a outro capítulo, anote no seu MUDANCAS.

## 1. Decisões do dono de 06/12 (autoridade máxima — já decididas)

| Código | Decisão |
|---|---|
| DD-39 (revista, já aplicada pelo E6) | Toda O.S. aprova a primeira peça; registrada no Fast; vendedor + coordenador de design; cliente também nos casos da DD-40 (pendente) |
| **DD-41** | **Carteira:** status do cliente = ativo / ex-cliente / prospect (aposenta "carteira inativa"/"inativos"); cada vendedor protege **20 empresas por 6 meses**; avisos ao vendedor a **90, 60, 30 e 15 dias**; teto de **100 por semana**. O rodízio ligado no Singu hoje não segue isto e não tem SDR cadastrado → [PARCIAL]/a ajustar. O regulamento de carteira de 2025 (COB-C4 C11) complementa no que não contradiz; onde contradiz, é divergência histórica |
| **DD-42** | **Avisos automáticos** (Finance gera, Zapp entrega): contas a pagar e a receber da semana toda segunda 07h; boleto 1 dia antes, no dia e em atraso (cliente + vendedor da carteira); relatório semanal "entregue sem faturamento" |
| **DD-43** | **Pagamento a fornecedor:** ver `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` (seção A inteira é vigente). Resumo: Finance paga, Supply pede; fabricado 50/50 (sinal até 50%, saldo após triagem aprovada — RN-21); saldo retido com OCF aberta; importadoras pela condição delas; **sem teto de valor**; quem autoriza: **até R$ 5.000 o analista financeiro (Clarkson), acima só a coordenadora financeira (Danila)**; PIX só na chave cadastrada e validada, titular = CNPJ, troca de chave = 24 h de espera + **videochamada gravada** (Google Meet ou vídeo do WhatsApp) guardada para sempre na ficha do fornecedor no Singu e ligada ao pagamento no Finance; **fornecedor novo é homologado pelo coordenador de compras ou pelo diretor comercial**; **quem envia o comprovante ao fornecedor é o Compras (Supply), uma vez só — é o Compras que mantém o contato com o fornecedor; o Finance paga, anexa o comprovante e avisa "pago"** (o plano FI-15/SU-28 e o achado C5-E1-03 estão revogados; o texto atual do manual em P23 está CERTO). O teto de R$ 3.000 dos planos (FI-07) está **revogado**. Estado: `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` aceita qualquer chave digitada → [A CONSTRUIR] |
| **DD-44** | Compra com **+2% (vidro/porcelana +3%)** também quando a gravação é externa; o pedido da LTP (15–20%) foi recusado |
| **DD-45** | **Toda interação com o contato fica registrada no Singu, para sempre:** WhatsApp, e-mail, ligação de voz, ligação de WhatsApp e **SMS** (enviado e recebido). Fontes: Zapp (WhatsApp, ligação WA, SMS — recomendação), Gmail/Fuxico (e-mail), Hello (voz). A limpeza de 730 dias do Zapp foi **desligada por decisão do dono** (PR em andamento). LGPD (pedido de eliminação/opt-out) = pendência jurídica |
| **DD-46** | **Promo Lux absorve redes sociais e fontes públicas e alimenta o Singu** (Singu é o dono do cadastro; Lux só alimenta). Hoje o Lux manda ao Bitrix, não ao Singu → [A CONSTRUIR] (COB-C4 L01–L06, COB-C6 C6-LUX) |
| **DD-47** | **Muita informação do Champions e do Singu alimenta o Zapp Web V2** (contexto da conversa por carteira, orçamento/pedido/etapa, cobrança, pós-venda) — desenho em `capitulos/anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` (decisões Z-D1..Z-D10 lá) |

Pendentes novos já numerados (o E10 escreve na Parte 10.2; os demais só citam): **DD-48** quando pagar o 2º 50% do fabricado (fim da fabricação × após triagem; recomendação: após triagem); **DD-49** RD Bonés por fatura mensal (recomendação: manter como exceção); **DD-50** RN-13 (perda acima de 2%) vale para gravadora externa? (recomendação: sim); **DD-51** LGPD × guarda para sempre (jurídico). Os demais pendentes que vierem dos COB: o E10 numera a partir de **DD-52**; os outros editores escrevem "decisão pendente — ver Parte 10.2" sem número.

## 2. Insumos

- `validacao/COB-C1.md` (Visão/Gestão), `COB-C2.md` (DP 5X1, Vision360, Bitrix 2026), `COB-C3.md` (operação: Fast, Gifts, Supply, Loggi, Lalamove, APIs de fornecedor/transportadora), `COB-C4.md` (comercial/finance no servidor, Lux), `COB-C5.md` (Acervo Ti01, planos E01–E17), `COB-C6.md` (+ partes A–D; Acervo Adm01, prospecção, marketing, linha do tempo). Cada achado tem "Onde entra" e "Texto pronto para colar": use o campo "Onde entra" para achar os seus (grep pelo número da Parte/§/P-nn).
- `capitulos/anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` (novo anexo, já pronto), `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md`, `validacao/MUDANCAS-E6.md` (o que o E6 já aplicou de primeira peça).
- Contradições entre achados e regras do dono: vale a regra do dono; o achado vira "divergência histórica" de uma linha, nunca regra.
- Não copie para o manual: perfis pessoais (concorrentes, LinkedIn de terceiros), câmera de banheiro (só como pendência jurídica na Parte 10), segredos, dados de cliente.

## 3. Saída

Capítulos editados + `validacao/MUDANCAS-<ID>.md` (o que aplicou, com o código do achado; o que não aplicou e por quê). Resposta final: caminho e 5 linhas.
