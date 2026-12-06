# Fluxos n8n × jornada do pedido — extração dos relatórios N3, N4 e N5 (06/12/2026)

**Insumos (só leitura):** `validacao/n8n/N8N-N3.md` (posições 171–237 + anexo 238–305), `validacao/n8n/N8N-N4.md` (posições 238–305), `validacao/n8n/N8N-N5.md` (14 fluxos sem dono, 36 arquivados, conferência dos 305). Cartões: `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` (citado como "plano:linha"). Passos: índice de `capitulos/03-JORNADA-DO-PEDIDO.md` linhas 63–100.

**Como ler:**
- Cada fluxo aparece **uma vez**, no passo principal. Exceções, para quem procura pelo outro passo: `Transportadora Pre Selecionada` (P25 e P26, porque o N4 o põe em P25) e `Painel Cotação Sync` (P26 e P35).
- **Ativo?** = Sim / Não (desligado) / Arquivado, como o relatório registrou em 06/12. "Nenhuma execução desde 04/12" vem do histórico do n8n, que guarda só ~2 dias (`N8N-N3.md:5`, `N8N-N4.md:219`): não prova que o fluxo parou.
- **RB-nnn:** sem observação = o cartão ou o mapa do plano (plano:540) cita o fluxo; "(pelo papel)" = o cartão cobre a função, mas não cita o fluxo; sem cartão = "sem cartão — NÃO VERIFICADO".
- **Fonte:** linha do relatório onde o fluxo está descrito (`N3` = `validacao/n8n/N8N-N3.md`, `N4` = `validacao/n8n/N8N-N4.md`, `N5` = `validacao/n8n/N8N-N5.md`).
- Nenhum segredo, caminho de webhook ou endereço interno foi copiado; só o **tipo** do segredo e o nó. Pessoas só pelo cargo.

## P01

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) | Não | Toda segunda 08h: usa até 30 clientes com site como semente, pede ao Lusha (API oficial) empresas parecidas e decisores, deduplica pelo site e cria negócio "[LOOKALIKE]" no Bitrix | Chave da API Lusha e token do Bitrix escritos no fluxo (N3:178) | Lux (ICP/lookalike) → Singu | RB-153 (pelo papel) | `validacao/n8n/N8N-N3.md:43` |
| My workflow 16 (`1r5dJ15brCNYz5mn`) | Arquivado | Rascunho da "Automatização CNPJá": busca empresas por filtros da Receita no CNPJá, guarda no Redis e cria itens na SPA de empresas do Bitrix | Chave do CNPJá e token do Bitrix escritos, legíveis mesmo arquivado (N3:181; N5:65) | Lux → Singu | RB-051 (pelo papel: o cartão cita a "Automatização CNPJá", da qual este é o rascunho) | `validacao/n8n/N8N-N3.md:46`; `validacao/n8n/N8N-N5.md:65` |
| Processa dados - Linkedin (`FmKbqDhnWGWNusrQ`) | Sim (sub-fluxo) | Para cada perfil achado: pede e-mail e telefone ao LeadContact (cookie de sessão), procura o contato no Bitrix pelo e-mail e cria contato + card na SPA de decisores, ou marca "duplicado" | Depende de cookie de sessão humano guardado em tabela lida com chave pública; deduplicação só por e-mail; chave do banco e token do Bitrix no código (N3:77, :151) | Lux (enriquecer decisor) → Singu (cadastro e dedupe) | RB-153 | `validacao/n8n/N8N-N3.md:77` |
| Prospecção B2B - Principal (`DebKpc40cZZawYJT`) | Não | Pega até 5 empresas pendentes, acha cada uma no painel da Lusha (cookie) e busca pessoas por departamento (padrão Compras, Marketing, RH); chama o sub-fluxo de perfis | Chaves do banco da VPS, Serper, Gemini e LeadContact escritas no nó de configuração; IA chamada direto, fora do Fator X (N3:80, :125, :195) | Lux → Singu; IA pelo Fator X | RB-153 (pelo papel) | `validacao/n8n/N8N-N3.md:80` |
| Prospecção B2B - Sub-Workflow Perfis (`rfpRcrI7ttaikSxb`) | Sim, mas só roda chamado pelo Principal, que está desligado | Por pessoa: e-mail e telefone (LeadContact), busca Google, resumo por IA (Gemini), perfil do LinkedIn por API interna com cookie; deduplica por e-mail, telefone ou nome+empresa e grava na tabela de prospecção | A versão em execução é anterior ao rascunho: sem as 3 tentativas do telefone e com a condição "telefone pronto" invertida (N3:81, :306); IA direto (N3:125) | Lux → Singu; IA pelo Fator X | RB-153 (pelo papel) | `validacao/n8n/N8N-N3.md:81` |
| Refesh Cookie Lusha (`tRym4qWqUTRcFuA1`) | Sim | A cada 20 min (7h–19h, seg–sex) testa o cookie da Lusha guardado no banco; se venceu, avisa no chat do Bitrix para alguém trocar à mão | A prospecção depende de cookie de sessão humano, não da API contratada (N3:89; N5:106) | Lux (Lusha pela API oficial, com chave da empresa) | RB-153 | `validacao/n8n/N8N-N3.md:89` |
| Captação de lead - Linkedin (`ZRnakqmCSpGub7Wu`) | Sim (versão em execução ≠ salva) | Chamado pela SPA de decisores do Bitrix: acha a empresa no painel da Lusha (cookie), traduz cada departamento pedido (mapa de 137 nomes), busca até 20 pessoas por departamento e chama `Processa dados - Linkedin`; departamento vazio vira card de aviso | Cookie vencido → card volta para erro e o vendedor só recebe "Aviso de Instabilidade", sem o motivo; departamento fora do mapa é ignorado em silêncio; webhook sem autenticação; na versão salva o nó do cookie está solto (N5:42, :98) | Lux → Singu | RB-153 (pelo papel: o cartão cita o sub-fluxo `Processa dados - Linkedin`) | `validacao/n8n/N8N-N5.md:42` |

## P03

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| SemiWoker - contatos_history (`klEJedpXaQsBqVil`) | Sim (sub-fluxo que se chama em laço; gatilho manual desligado) | Baixa planilhas do Drive listadas no banco da VPS, usa IA (OpenAI) para achar as colunas nome/celular/e-mail, normaliza o número (55 + DDD + 9) e grava a lista de contatos para disparo | Importação em massa fora do Singu e IA direto, contra regra do dono (N3:125, :127); nenhuma execução desde 04/12 (N4:56) | Singu (único lugar de importação em massa); IA pelo Fator X | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:248`; `validacao/n8n/N8N-N4.md:56` |
| SemiWoker - extracao de contatos (`dfULpkfrHccnAcIr`) | Não | Versão maior do anterior: também lê XML de NF-e de terceiros e manda cadastrar emitente e destinatário como empresas | Importação em massa e NF-e de terceiros como base de prospecção, contra regra do dono (N3:127) | Singu (importação com origem); desligar a versão n8n | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:249`; `validacao/n8n/N8N-N4.md:57` |

## P05

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Worker - Busca maior pelo nome cloente (`u3VhHMslQJZkk8pX`) | Sim (sub-fluxo) | Procura o telefone do WhatsApp nas cópias locais de contatos/empresas e no histórico; se não acha, pede à IA (OpenAI) para adivinhar nome do cliente e da empresa pelos nomes salvos | SQL montado com o telefone colado no texto (risco de injeção) (N3:290); nós de criação no Bitrix com dados de teste fixos (N4:98); nenhuma execução desde 04/12 | Singu (dono do contato) + Zapp (ficha ao lado da conversa); IA pelo Fator X | RB-031 | `validacao/n8n/N8N-N3.md:290`; `validacao/n8n/N8N-N4.md:98` |
| Worker - classifica conversa (`4PXSguIhzBIQ1REo`) | Sim (sub-fluxo) | Converte o "@lid" do WhatsApp em telefone, junta o histórico da conversa e pede à IA (OpenAI) o nome do cliente e da empresa que ele representa | 2º agente de teste com telefone de pessoa fixo como chave de memória (N3:291, :219); IA direto (N3:125); nenhuma execução desde 04/12 (N4:99) | Zapp + Singu; IA pelo Fator X | RB-031 | `validacao/n8n/N8N-N3.md:291`; `validacao/n8n/N8N-N4.md:99` |
| worker - formata mensagem (`1B5BXzMg9dDYtBu2`) | Sim (sub-fluxo) | Classifica cada mensagem (texto, áudio, imagem, PDF…), baixa a mídia, transcreve/descreve/lê por IA e grava como histórico da conversa | Nó solto chamado "insert ai message" que, se ligado, **apaga** o histórico do número da empresa (N4:100); IA direto (N3:125) | Zapp (mensagens, mídia, transcrição) + Fator X | RB-031 | `validacao/n8n/N8N-N3.md:292`; `validacao/n8n/N8N-N4.md:100` |

## P10

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Proposta Comercial PDF (`2suix2f2syy14l5K`) | Sim | Robô do orçamento do Bitrix: lê orçamento, itens e mockup, monta a proposta A4, converte em PDF, sobe no Drive do Bitrix e anexa ao orçamento | Texto fixo "válido por 15 dias" (o dono manda 7) (N3:121); "pagamento após a entrega" fixo; token do Bitrix em 4 nós (N3:153); nenhuma execução desde 04/12 | Gifts (PDF da proposta) → Champions (envio) | RB-034 | `validacao/n8n/N8N-N3.md:79` |

## P14

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) | Sim | A cada 5 min (7h–19h, seg–sex) lê a planilha de vendas, grava as linhas novas e atualiza os pedidos já existentes (vendas e ordens de compra) no banco da VPS | Meses (Novembro/Dezembro) e ano 2026 fixos no código: para em janeiro se ninguém mexer (N3:15, :33; plano:496); a planilha é a fonte | Champions (dono do pedido) + Supply (OC); a planilha some | RB-151; RB-141 | `validacao/n8n/N8N-N3.md:33` |

## P15

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Semiworker - Cadastra empresas da nfe (`rzxZQEJAd4jza9vo`) | Sim (sub-fluxo; quem o chama está desligado) | Recebe CNPJ, razão social e telefone tirados de NF-e, acha o nome do cliente pela conversa (IA) e chama o "[3] Fluxo Buscador", que cadastra cliente e empresa no Bitrix (também P01) | Cadastro a partir de NF-e/WhatsApp fora do Singu (N3:127); nenhuma execução desde 04/12 (N4:58) | Singu (cadastro do cliente) + Zapp (conversa) | RB-031 (pelo papel: o cartão cita o "Cadastra cliente e empresa") | `validacao/n8n/N8N-N3.md:250`; `validacao/n8n/N8N-N4.md:58` |

## P16

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Sync Aprovação → Atualizar Planilhas (`XlB5aPi5yjy7nfV1`) | Sim | Quando o Painel Financeiro aprova ou recusa o pedido, escreve APROVADO/RECUSADO (com quem aprovou e o motivo) na linha do pedido da planilha de cada vendedor (o N3 põe em P13–P16) | Lista de vendedores e meses ativos (Novembro/Dezembro) fixos no código (N3:268); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:76) | Champions (status e aprovação do pedido); a planilha some | RB-046 | `validacao/n8n/N8N-N3.md:268`; `validacao/n8n/N8N-N4.md:76` |

## P18

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Orçamento Comercial (`4yICyTR01oWCAc9Y`) | Sim | Robô do Bitrix: pelo grupo do produto grava no item o grupo de produção (fabricado personalizado, fabricado liso, pronta-entrega liso), o fornecedor principal, os secundários e as fotos do SKU | Token do Bitrix em 7 nós, inclusive dentro do código (N3:148); nenhuma execução desde 04/12 | Champions (grupo do item) lendo o Gifts (fornecedores e fotos) | RB-038 | `validacao/n8n/N8N-N3.md:70` |

## P19

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Sincronizar Data Limite de Despacho entre SPA (`u1MoxDqbIimUgxzN`) | Sim | Quando a data-limite de despacho é definida no negócio, copia a data para 5 cartões ligados (item, revenda, ordem de compra, acompanhamento, fechamento de O.S.) | Copia a data de cartão em cartão em vez de ter um dono só (N3:253; plano RB-086); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Champions/Finance/Loggi (a data nasce no pedido; os outros leem) | RB-086 | `validacao/n8n/N8N-N3.md:253`; `validacao/n8n/N8N-N4.md:61` |
| Enviar Fatura SPA (`mBMNnJwiHW5s3ANS`) | Arquivado | Robô do negócio: criava "Contas Receber" na SPA de contas a receber com o valor do negócio e a descrição dos produtos | Etapa de outra SPA (erro de cópia); token do Bitrix em 5 nós (N5:57) | Finance (títulos a receber) | RB-141 (pelo papel: o cartão cobre a SPA de contas a receber) | `validacao/n8n/N8N-N5.md:57` |
| Enviar Fatura SPA (`RH2ITiOOVv00CU14`) | Arquivado | Versão anterior do de cima (com 3 nós de consulta soltos) | Mesmo erro de etapa; token do Bitrix em 8 nós (N5:58) | Finance (títulos a receber) | RB-141 (pelo papel) | `validacao/n8n/N8N-N5.md:58` |

## P20

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Criação de tarefas p/ fechamento (`3DdG6GyWNxDsZljU`) | Arquivado | A cada 3 min lia a planilha de fechamentos de arte e criava no Bitrix uma tarefa por pedido (responsável fixo), marcando "SINCRONIZADO" | Responsável fixo; planilha de teste como fonte; token do Bitrix escrito (N5:54) | Design (fechamento de O.S.) | RB-065 (pelo papel: quadro Fechamento de O.S.) | `validacao/n8n/N8N-N5.md:54` |

## P22

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Integração Bitrix24 com API de 2 Fornecedores (`WKC0KViNvm9RCwc2`) | Sim | Só tem o nó de entrada: recebe a chamada do Bitrix (novos pedidos a fornecedores) e não faz nada | Ativo e vazio: sem resposta e sem gravação (N3:14, :35) | Supply (pedido ao fornecedor) — desligar | RB-215 (pelo papel) | `validacao/n8n/N8N-N3.md:35` |
| notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) | Não | Recebe pedidos vindos de planilha e posta no chat do Bitrix "materiais aguardando compra há mais de 24 horas", por mês | Fonte é planilha; token do Bitrix escrito (N3:186) | Supply (fila de compra com prazo) + aviso pelo Zapp | RB-078 (pelo papel: prazo de cotar e comprar) | `validacao/n8n/N8N-N3.md:62` |
| Solicitar Pedido SPOT (`bpe6eGB5Yu0XvlDs`) | Sim (versão em execução ≠ rascunho) | Robô da ordem de compra: lê o SKU SPOT, autentica e cria o pedido na SPOT (item simples, sem amostra, PIX); grava o nº do pedido e o status no card | Chave SPOT na URL e token do Bitrix (N3:160; N4:160); a versão em execução não monta a mensagem de sucesso (N4:64); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Supply (OC ao fornecedor, integração SPOT) | RB-215 | `validacao/n8n/N8N-N3.md:256`; `validacao/n8n/N8N-N4.md:64` |
| Solicitar Pedido XBZ via Bitrix24 (`wvjTscMEAeP0pHdZ`) | Sim | Robô da ordem de compra: acha o código XBZ (cache no produto ou busca na API) e envia o pedido à XBZ (mesmo tipo de pagamento e de entrega sempre); grava nº e status no card | Defeito provável: sem código em cache, o caminho passa pelo nó «Extrair CodigoXbz», que está desativado — o pedido não sai e o card fica sem explicação (N4:65); token XBZ e token do Bitrix escritos (N3:161) | Supply (integração XBZ) + Gifts (códigos XBZ) | RB-215 | `validacao/n8n/N8N-N3.md:257`; `validacao/n8n/N8N-N4.md:65` |
| Cancelar Pedido SPOT (`sZioc7vi6y9h7Sg2`) | Sim (versão em execução ≠ salva) | Robô da ordem de compra: cancela o pedido na SPOT com motivo fixo "pedido do cliente"; marca "ANULADA" e comenta, ou comenta o erro (também P24) | A versão em execução lê o parâmetro `CodigoPedido`; a salva lê `NumeroPedido` — publicar a salva sem ajustar o Bitrix para o cancelamento (N5:15, :40); chave SPOT na URL; webhook sem autenticação | Supply (cancelar pedido ao fornecedor, com confirmação humana) | sem cartão — NÃO VERIFICADO (RB-215 cobre só o pedido) | `validacao/n8n/N8N-N5.md:40` |
| Cancelar Pedido XBZ via Bitrix24 (`cOU48PCeRzLBNlEl`) | Sim | Cancela o pedido na XBZ e interpreta as respostas (conta bloqueada, em separação/finalizado, número inválido, erros); grava e comenta no card (também P24) | Dá "sucesso" com HTTP 200 + número do pedido mesmo sem o status "CANCELADO" — risco de falso sucesso (N5:15, :41); token XBZ no cabeçalho; webhook sem autenticação | Supply (cancelar pedido ao fornecedor) | sem cartão — NÃO VERIFICADO (RB-215 cobre só o pedido) | `validacao/n8n/N8N-N5.md:41` |

## P23

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Integração Bitrix24 - Banco Inter (`Csrhobs8yljqxKBo`) | Arquivado | Protótipo: token do Inter (produção e sandbox), consulta de saldo **em produção**, PIX e boleto de teste em sandbox (também P40) | Chave privada, certificado, client id e segredo de produção do Inter escritos no nó «Banco Inter Produção» — legíveis mesmo arquivado (N3:12, :34, :173; N5:62) | Finance (pagamento e boleto pelo banco) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:34`; `validacao/n8n/N8N-N5.md:62` |
| notificacao-pagamento-realizado (`ftBej5v9VhQDOrjp`) | Não | Formata "pagamento realizado" (fornecedor, cliente, produto, valores) e posta no chat de Compras do Bitrix | Token do Bitrix escrito (N3:187) | Finance avisa "pago" → Supply, pelo Zapp | RB-013 (pelo papel: comprovante ao Compras) | `validacao/n8n/N8N-N3.md:63` |
| notificacao-solicitar-pagamentos (`XRQW5BtX7mCDEjZN`) | Não | Formata "Pagamento Solicitado" (total ou parcial/sinal) e posta no chat do Financeiro | Token do Bitrix escrito (N3:191) | Finance (fila de pagamentos); Supply pede | RB-009 (pelo papel) | `validacao/n8n/N8N-N3.md:67` |
| PIX - Validacao (`zIIqqtHdpeU17O9q`) | Sim | Robô da SPA de pagamentos: normaliza a chave PIX, procura na tabela de chaves de fornecedor e, pelo estado (validada, em validação, bloqueada, desativada, nova), comenta, aciona Compras e move o card para "Pagamento Autorizado" | **Grave:** os 3 UPDATE (nós «Chave Valida», «Chave Validada», «Chave Bloqueada») não têm filtro — validar uma chave valida **todas**, inclusive bloqueadas; um bloqueio volta todas para "em validação" (N3:10, :74); sem espera de 24 h, videochamada nem titular = CNPJ (N3:122); nenhuma execução desde 04/12 | Finance (pagar só na chave validada) + Singu (chave na ficha do fornecedor) | RB-015; RB-016 | `validacao/n8n/N8N-N3.md:74` |
| Sync Contas a Pagar -> pagamentos_diarios (`HFYoOtPpwOtZJsNR`) | Sim | A cada 3 min (7h–19h, seg–sex) lê a planilha "Contas a Pagar" e copia para a tabela de pagamentos diários do banco da VPS | Lê só Janeiro–Novembro, com ano 2026 fixo: dezembro não chega ao Painel Financeiro (N3:15, :269; N4:19, :77) | Finance (fila de contas a pagar; a planilha some) | RB-009 | `validacao/n8n/N8N-N3.md:269`; `validacao/n8n/N8N-N4.md:77` |
| Valida Chave Pix (`HXSznVUM3oFYY766`) | Arquivado | Só o gatilho: rascunho da validação de chave PIX que ninguém terminou | Vazio (1 nó) (N4:42) | Finance (pagar fornecedor só na chave validada) | RB-015 (pelo papel) | `validacao/n8n/N8N-N4.md:42`; `validacao/n8n/N8N-N5.md:84` |
| webhook - atualizacoes (`jCkgUxGcuDPOKyEG`) | Sim | Recebe o retorno do Banco Inter (pagamento) e repassa o movimento ao serviço de pagamentos (`<mascarado>`) | A conferência de pagamento duplicado (Redis / "PAGAMENTO INICIADO") está solta, sem uso (N3:288; N4:18); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:96) | Finance (conciliação do pagamento ao fornecedor) | RB-012 | `validacao/n8n/N8N-N3.md:288`; `validacao/n8n/N8N-N4.md:96` |

## P24

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Sincronizar Status Pedidos XBZ → Bitrix24 (`VESO9fdjWSCBmPy7`) | Não | A cada 15 min (7h–19h, seg–sex) consulta os pedidos na XBZ e atualiza o status do pedido e do pagamento no card de acompanhamento | Usuário e senha do portal XBZ na URL; token do Bitrix (N3:205; N4:159) | Supply (acompanhar pedido no fornecedor) | RB-075 (pelo papel: status do pedido por fornecedor) | `validacao/n8n/N8N-N3.md:255`; `validacao/n8n/N8N-N4.md:63` |
| SPOT - GESTÃO DE PEDIDOS (`2PvnD15sj7AhsOgB`) | Não | Manual: consulta os pedidos SPOT em produção, aguardando estoque e enviados e monta um resumo | Não grava em lugar nenhum (N3:263) | Supply (acompanhar pedido de compra) | RB-075 (pelo papel) | `validacao/n8n/N8N-N3.md:263`; `validacao/n8n/N8N-N4.md:71` |

## P25

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Transportadora Pre Selecionada (`AB67ZncaJjTJSw2Y`) — linha completa em P26 | Sim | Copia a transportadora "pré-selecionada" do planejamento logístico para a cotação (o N4 põe em P25) | Ver P26 | Loggi | RB-084 | `validacao/n8n/N8N-N4.md:88`, `:122` |

## P26

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| 🚚 LLM-F01 — Cotação Lalamove (`okL0T8PgxeyFOnUn`) | Não | Lê os endereços do card Lalamove, geocodifica, escolhe o veículo, pede cotação à Lalamove e grava cotação, paradas e preço no card | Segredo de **produção** da Lalamove no código de assinatura; chave do serviço de geocodificação na URL (N3:177) | Lalamove V2 (cotação urbana) | RB-089; RB-090 (pelo papel) | `validacao/n8n/N8N-N3.md:42` |
| Ranking de Transportadoras (`iafsX9tKDHSHIFty`) | Sim | Chamado pelo Bitrix: lista as cotações de transporte, ordena por valor e por prazo e grava "Nº melhor valor" e "Nº melhor prazo" em cada uma | O parâmetro Negocio é lido mas não filtra: classifica juntas as cotações de todos os negócios, e só a 1ª página de 50 (N3:85) | Loggi (comparação de cotações) | RB-084 | `validacao/n8n/N8N-N3.md:85` |
| Transportadora Pre Selecionada (`AB67ZncaJjTJSw2Y`) | Sim | Copia transportadora, contato e valor do frete marcados "pré-selecionada" no planejamento logístico para o card de cotação, ligando os dois | Sem pré-selecionada, o fluxo para com erro sem avisar ninguém (N3:280); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:88) | Loggi (escolha da transportadora) | RB-084 | `validacao/n8n/N8N-N3.md:280`; `validacao/n8n/N8N-N4.md:88` |
| Criar SPAs por Transportadoras\|PlanejamentoLOG (`Y62smYPd3SrEFCCD`) | Arquivado | Para cada transportadora marcada no card de cotação, criava um card-cópia com produto, quantidade, valor e anexo, ligado ao card de origem | Token do Bitrix escrito (N5:55) | Loggi (uma cotação por transportadora) | RB-084 | `validacao/n8n/N8N-N5.md:55` |
| Cria SPA Orders - Lalamove (`z02Ag4YAzW3ZvW5T`) | Arquivado | Do negócio, criava um item Lalamove por produto, com endereços, categoria, instruções e data agendada | Data agendada gravada sem converter para UTC (N5:56); token do Bitrix escrito | Lalamove V2 | RB-089 (pelo papel) | `validacao/n8n/N8N-N5.md:56` |
| Painel Cotação Sync (`O9ZOSlPDiMrgPTxn`) — linha completa em P35 | Sim | Cota o frete em 13 transportadoras para o Painel de Cotação | Ver P35 | Loggi | RB-085 | `validacao/n8n/N8N-N3.md:71` |

## P27

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Taxa de Urgencia (`wllVoeYCo2VmiP3i`) | Sim | Robô da SPA Lalamove: assina e envia a taxa de prioridade da corrida (só sobe, não passa da cotação); comenta e move o card | Chave e segredo da Lalamove no código (N3:164); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:81) | Lalamove V2 (já tem a taxa de prioridade) | RB-213; RB-094 | `validacao/n8n/N8N-N3.md:273`; `validacao/n8n/N8N-N4.md:81` |
| Taxa de Urgencia (`gVX89lBUf01o0DXF`) | Arquivado | Cópia idêntica do ativo de cima | Chave e segredo da Lalamove no código — arquivar não protege (N4:40; N5:20, :82) | Lalamove V2 — desligar (duplicado) | RB-213 (pelo papel) | `validacao/n8n/N8N-N4.md:40`; `validacao/n8n/N8N-N5.md:82` |
| Trocar Motorista (`Z1vK1kWNgEZnbhnP`) | Sim | Pede à Lalamove a troca do motorista por um dos 4 motivos aceitos; trata a recusa ("cedo demais, só cancelando") e move o card | Chave e segredo da Lalamove no código (N3:166); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:89) | Lalamove V2 (só gerente troca) | RB-213 | `validacao/n8n/N8N-N3.md:281`; `validacao/n8n/N8N-N4.md:89` |
| Change Driver LOG (`zeVvsxdLCivhWLZx`) | Arquivado | Versão antiga do Trocar Motorista | Chave e segredo da Lalamove no código (N5:52) | Lalamove V2 — desligar | RB-213 (pelo papel) | `validacao/n8n/N8N-N5.md:52` |
| Cancelar Corrida Lalamove (`Ij0aineZTF3Yg7zQ`) | Sim | Robô da SPA Lalamove: assina e cancela a corrida na Lalamove; move o card para "cancelado" e comenta | **Defeito:** só a resposta 422 é tratada como erro; 409 ("não pode mais cancelar"), 401 e 500 caem no caminho de sucesso — o card vai para "cancelado" e o Bitrix escreve "Pedido Cancelado com Sucesso" sem a corrida ter sido cancelada (N5:14, :39); chave e segredo da Lalamove no nó Code; webhook sem autenticação | Lalamove V2 (já cancela direito) | RB-094 (pelo papel: regra de cancelamento) | `validacao/n8n/N8N-N5.md:39` |
| Cancela Order LOG (`uxC8cC4WWbJY0eHL`) | Arquivado | Cópia exata do Cancelar Corrida Lalamove | Mesmo defeito do 422; mesma chave da Lalamove (N5:50) | Lalamove V2 — desligar (duplicado) | RB-094 (pelo papel) | `validacao/n8n/N8N-N5.md:50` |

## P28

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| notificação-quantidade-faltante (`LkuB8TcE2shKkaZf`) | Não | Recebe da planilha de ordens de compra os pedidos com item faltante e posta no chat "materiais faltantes para envio", por mês | Fonte é planilha; token do Bitrix escrito (N3:189) | Estoki (diferença recebida) / Supply, aviso pelo Zapp | sem cartão — NÃO VERIFICADO (mais próximo: RB-102, ocorrência de fornecedor) | `validacao/n8n/N8N-N3.md:65` |

## P34

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| My workflow 24 (`6Mhcc1306Sv0HZL4`) | Arquivado | Protótipo da etiqueta de volume 10×15 cm com código de barras, junto da DANFE, do nº da NF e do total de volumes (HTML → PDF) (também P37) | Protótipo nunca ligado (N3:51; N5:70) | Estoki (etiqueta de volume) | RB-125 (pelo papel: impressão de NF e etiquetas) | `validacao/n8n/N8N-N3.md:51`; `validacao/n8n/N8N-N5.md:70` |

## P35

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Painel Cotação Sync (`O9ZOSlPDiMrgPTxn`) | Sim (5 execuções OK em 05/12) | Chamado pelo Painel de Cotação da VPS: cota em paralelo em 13 transportadoras e devolve OK / sem atendimento / erro de rede / erro; não grava (também P26–P27) | Jamef chamada na API de **homologação**; NF padrão R$ 1.000 quando falta valor; senhas e tokens de ~13 transportadoras escritos no fluxo (N3:71, :149) | Loggi (tabela de frete e escolha) | RB-085 | `validacao/n8n/N8N-N3.md:71` |

## P36

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| NFe Bling (`TVBNj3IFZPMa8aEj`) | Sim | Robô do card: lê produtos e NCM, acha/cria o cliente no Bling, cria e emite a NF-e, baixa a DANFE, gera etiquetas de volume, sobe no Drive e atualiza o card; sem produto/NCM → "Pendência" | Token do Bitrix em ~15 nós (N3:145); nenhuma execução desde 04/12; o plano registra, pelo N2, que o nó de criação não está ligado à emissão — NÃO VERIFICADO nestes relatórios (plano:495) | Finance (emissão de NF; NCM vem do Gifts) | RB-130 | `validacao/n8n/N8N-N3.md:53` |
| Nfe Bling - Endereço Diferente (`BOvTngw6bu8QKwyG`) | Sim | Mesma emissão, com o endereço de entrega diferente saindo na NF | Token do Bitrix escrito (N3:146) | Finance lendo o endereço de entrega do Singu/Champions | RB-130 | `validacao/n8n/N8N-N3.md:54` |
| Nfe Cancelamento (`u0oL20xK1jbeBmzC`) | Arquivado | Conferia a NF no Bling e apagava a NF do banco, a NF de venda do pedido e as cotações de frete ainda não coletadas | **Apaga** a NF do banco (não marca), mesmo com a NF ainda válida no Bling (N3:55, :123; N5:72) | Finance (cancelar marca, não apaga) | RB-131 | `validacao/n8n/N8N-N3.md:55`; `validacao/n8n/N8N-N5.md:72` |
| NFe Financeiro - Reemissão (`HbmikHJB2p32AX9E`) | Sim | Limpa número, chave, PDF e XML da NF e chama de novo o fluxo principal, reaproveitando o rascunho do Bling | Nenhum defeito descrito (N3:56) | Finance | RB-131 | `validacao/n8n/N8N-N3.md:56` |
| Nota Fiscal - Painel Financeiro (`kfNhnBZZ50ITnlqk`) | Sim (mexido em 05/12) | Motor atual da NF, chamado pelo Painel Financeiro da VPS: confere NCM e itens, acha/cria o cliente no Bling (com dados da Receita), cria e emite a NF, baixa a DANFE, gera a etiqueta e grava EMITIDA ou ERRO | Chave do CNPJá e chave de serviço do banco da VPS escritas no fluxo (N3:147); fluxo de processo mexido depois do congelamento do Bitrix (N3:131); só 2 execuções manuais em 05/12 | Finance (hoje a NF real sai daqui) | RB-130 | `validacao/n8n/N8N-N3.md:58` |
| notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) | Não | Recebe a lista de pedidos pendentes de NF (de planilha) e posta no chat "aguardando emissão de NF", por mês | Fonte é planilha; token do Bitrix escrito (N3:183) | Finance (fila de NF a emitir) + aviso pelo Zapp | RB-130 (pelo papel: tarefa "Faturar e emitir NF") | `validacao/n8n/N8N-N3.md:59` |
| Refresh Token Bling (`9tGeALbbS0LxNMBk`) | Sim (OK em 06/12) | A cada 3 h renova o token das 3 contas Bling e grava na tabela | Falha só vai ao log, ninguém é avisado; client secret e tokens das 3 contas em texto numa tabela (N3:90, :219) | Finance (Bling por empresa emissora) | RB-018 | `validacao/n8n/N8N-N3.md:90` |

## P38

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) | Sim | Recebe os eventos da Lalamove e, pelos 7 estados da corrida, muda a etapa do card, grava os dados do motorista e o comprovante de entrega (também P27/P39 urbano) | Chave e segredo da Lalamove em 6 códigos de assinatura; token do Bitrix em ~14 nós (N3:144); nenhuma execução desde 04/12 | Lalamove V2 (já recebe o evento) | RB-090 (o cartão cita `Lalamove LOG - Atualização Status`, N2-154 = este fluxo) | `validacao/n8n/N8N-N3.md:38` |
| Lalamove Webhook - Produção (`WAFuB3584PswYNvs`) | Arquivado | Só o nó de entrada, sem ação (substituído pelo de cima) | Vazio (N3:39; N5:63) | Lalamove V2 — desligar | RB-090 (pelo papel) | `validacao/n8n/N8N-N3.md:39`; `validacao/n8n/N8N-N5.md:63` |
| ⚠️ Risco de Atraso → Bitrix24 (`PnyehmCqCdEyRuWS`) | Sim (3 execuções OK em 06/12) | Chamado pelo Painel de Logística da VPS: busca empresa, vendedor e itens da entrega e avisa o vendedor e gestores pelo bot do Bitrix | Chave de serviço do banco da VPS em texto (N4:54); webhook sem senha (N4:183); fluxo mexido depois do congelamento do Bitrix (N3:131) | Loggi (rastreio) + aviso pelo Zapp | RB-136 | `validacao/n8n/N8N-N3.md:246`; `validacao/n8n/N8N-N4.md:54` |
| Tracking Painel - 30 Minutos (`5N2O9ixURBtkViHB`) | Sim (OK em 06/12) | A cada 30 min (8h–23h) pega até 50 cotações com rastreio ainda não entregues e dispara a consulta à transportadora, uma a uma | Chave de serviço do banco da VPS escrita no nó Config (N3:165; N4:87) | Loggi (rastreio) | RB-135 | `validacao/n8n/N8N-N3.md:279`; `validacao/n8n/N8N-N4.md:87` |

## P39

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| notificação-entregas-semanais (`JGqBzpWVUTlBP3Eb`) | Não | Recebe as entregas previstas da semana e posta no chat do Bitrix, por data e dia da semana (também P38) | Token do Bitrix escrito (N3:184) | Loggi (agenda de entregas) + Zapp | sem cartão — NÃO VERIFICADO (mais próximo: RB-136) | `validacao/n8n/N8N-N3.md:60` |

## P40

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| notificação-parcelas-vencidas (`eG37xUlEzKsmemnN`) | Não | Recebe de planilha/Apps Script as parcelas vencidas há mais de 1 dia e posta no chat do Financeiro, por data | Fonte é planilha; token do Bitrix escrito (N3:188) | Finance (cobrança) + aviso pelo Zapp | RB-142 (pelo papel: régua de cobrança) | `validacao/n8n/N8N-N3.md:64` |
| notificação-recebimentos-semanais (`0j32OPBExhsDnA5d`) | Não | Ordena e soma os recebimentos da semana e posta no chat | Token do Bitrix escrito (N3:190) | Finance (painel de contas a receber) | RB-144 (pelo papel: contas a receber da semana) | `validacao/n8n/N8N-N3.md:66` |
| Reconciliação Vendas 2025-2026 (Planilha x Banco) (`BnKuA1neyYErZoPv`) | Arquivado | Diário 06h (desligado): comparava pedidos e valores da planilha de vendas com o banco da VPS e gravava as diferenças | Nenhum defeito descrito; some com a planilha (N3:88; N5:75) | Finance/Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:88`; `validacao/n8n/N8N-N5.md:75` |
| SUB - Resumo Financeiro Consolidado (`bi7cqdOxLfoWBdrg`) | Arquivado | Ferramenta da IA financeira: lia contas a receber das planilhas e calculava total, ranking de devedores, faixas de atraso 1–30/31–60/61–90/>90 e a parcela mais antiga | Nenhum defeito descrito; lê planilha (N4:39; N5:81) | Finance (inadimplência) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N4.md:39`; `validacao/n8n/N8N-N5.md:81` |
| Sync Parcelas ReceberBD → Supabase (`ioW7QADOTqJ0yTF7`) | Não | A cada 2 h lia a planilha de contas a receber e mandava em lotes à função do banco da VPS que insere, atualiza e baixa parcelas (também P19) | Parcela com "pago em" vira PAGO mesmo com outro status escrito (N4:79) | Finance (títulos a receber) | RB-141 (pelo papel) | `validacao/n8n/N8N-N3.md:271`; `validacao/n8n/N8N-N4.md:79` |
| teste drive (`PyRGxpgAOwVRXAwN`) | Não | Protótipo: do card de faturamento criava um card de boleto com valor e produtos e anexava a DANFE | Token do Bitrix em 8 nós (N4:168) | Finance (boleto/cobrança) — desligar | RB-143 (pelo papel) | `validacao/n8n/N8N-N3.md:275`; `validacao/n8n/N8N-N4.md:83` |
| webhook - asaas (`rlO4kTg2kGcHDAud`) | Sim | Endereço configurado no Asaas: responde sempre "APPROVED" e não faz mais nada | Os avisos de cobrança/pagamento do Asaas são descartados e qualquer chamada é "aprovada" (N3:18, :287; N4:18); se o endereço está cadastrado no Asaas como validação: NÃO VERIFICADO (N4:137) | Finance (receptor do Asaas com assinatura e baixa do título) | RB-143; RB-211 | `validacao/n8n/N8N-N3.md:287`; `validacao/n8n/N8N-N4.md:95` |
| [Financeiro] Importar Planilhas → vendas_unificadas + parcelas (`6tELLoj7nJ8NqKjH`) | Arquivado | Disparo único: carregava as planilhas de controle de venda (2025 e 2026) e as parcelas no banco da VPS (também P19) | Carga inicial; o Finance não lê essa tabela (N5:59) | Finance | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:59` |

## P44

Premiação de incentivo de vendas (fora da comissão). O N5 põe estas regras em P44 (`validacao/n8n/N8N-N5.md:91`). Nenhum cartão do plano cita premiação ou campeonato (grep "Campeonato", "premia" sem resultado em cartão).

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Parabenizar Vendedor Cliente Ativado ou Recuperado (`fmqK2n1znqhNNSSp`) | Não | De hora em hora busca empresas novas ou reativadas no dia e manda parabéns ao vendedor pelo bot do Bitrix (1 por empresa por dia) | Lista fixa de 9 vendedores no código (N3:133); chave de serviço do banco da VPS em 3 nós (N3:193) | Champions (gamificação) + Zapp; status ativo/ex-cliente vem do Singu | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:72` |
| Ranking Fechamento mês semana Mil (`obdC0ZAnzCyVTtrS`) | Não | Campanha de set/2026: ranking da semana com barra da meta (R$ 200 mil) a cada vendedor pelo bot | Agenda fixa de uma campanha; lista fixa de vendedores (N3:86, :133) | Champions (ranking e metas) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:86` |
| Ranking   Final de Mes (`HDlNeOQoV2Es1jmq`) | Não | Igual ao de cima, com a meta da etapa de fim de mês (R$ 100 mil) | Agenda fixa; lista fixa de vendedores (N3:87) | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:87` |
| Resultado Final 18 horas (`CB7EBfEs9jOWVFtx`) | Não | Campanha de 14/08: resultado do dia e prêmio a cada vendedor pelo bot | Nó «Supabase - Empresas Final» solto do «Merge»: o prêmio por empresa nova/resgatada nunca entra na mensagem (N4:51) | Champions apura, DP V3 paga | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:243`; `validacao/n8n/N8N-N4.md:51` |
| Resultado Final Bolao (`5Zl1XVBs6DUhD7Jb`) | Não | Campanha de 14/08: lê a enquete do Bitrix e o ranking do dia e anuncia quem acertou o campeão (R$ 150) | Nenhum defeito descrito | Champions (ou desligar) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:244`; `validacao/n8n/N8N-N4.md:52` |
| ⏰  TIC TAC (`9MTIr2Pm01ggbxpX`) | Não | Campanha de 13/07: "faltam 30 min, R$ 100 em jogo, prazo 18h" a 8 vendedores pelo bot | Nenhum defeito descrito | Champions + Zapp | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N3.md:277`; `validacao/n8n/N8N-N4.md:85` |
| 🏆 Campeonato 50k / Empresa ativadas - Resultado Final (`7BThdovpgyFQ3eUA`) | Não | 14/07 18h: fechamento do dia (meta R$ 50 mil → R$ 200; R$ 100 por empresa nova/resgatada) a 9 pessoas pelo bot | Lista fixa de destinatários; chave de serviço do banco da VPS (N5:30) | Champions (premiação fora da comissão) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:30` |
| 📊 Campeonato Diario (`EZPxYblUFJn1NuwX`) | Não | 22/10: ranking do dia por vendedor; só o 1º ganha (R$ 200 acima de R$ 50 mil; R$ 400 acima de R$ 100 mil) | Nó «Supabase - Ranking1» solto (N5:31) | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:31` |
| 🚀 Campeonato - Diario (`6lF8qFdewBUvvrU2`) | Não | Mensagem de abertura da dinâmica do dia (diária, semanal, ativação) | Exige "aprovação do financeiro por e-mail", contra aprovação dentro do sistema (N5:103) | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:32` |
| 🚀 Campeonato - Diario Final de Mes (`bMOBmMr3ZPVSppEs`) | Não | Texto da competição de fim de mês (1º acima de R$ 100 mil → R$ 1.000) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:33` |
| 🚀 Campeonato - Diario SerieB (`F31cUA9OOvch7jdD`) | Não | Anúncio da Série B (2 vendedores; líder acima de R$ 20 mil → R$ 400) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:34` |
| 📊 Campeonato - Ranking Ao Vivo (`3YT3jlBrTOyO4gbz`) | Não | 19–23/10: barra de progresso da meta semanal (R$ 200 mil), sem nomes | O nome do nó diz "12h/14h/16h" e a agenda é outra (N5:35) | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:35` |
| 🏆 Campeonato - Resultado Final (`bpRAT91GP3NWJY3j`) | Não | 13/07: campeão do dia leva R$ 100, sem valor mínimo | Nome diz 17:50, agenda é 18:00 (N5:36) | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:36` |
| Campeonato - Semanal (`lLMuG710BrXi12tm`) | Não | Anúncio da premiação semanal (R$ 200 mil na semana → R$ 1.000; + R$ 1.000 ao 1º com meta) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:37` |
| 📊 Campeonato - SerieB (`fJ84RXmAA03XaYqf`) | Não | 31/08: ranking da Série B aos 2 vendedores | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N5.md:38` |

## P45

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) | Não | 21/09: mensagem aos vendedores sobre o rodízio anual dos clientes inativos — mandar a lista dos ativos até 30/09 (também P02) | Contradiz a regra do dono (vendedor protege 20 empresas por 6 meses, com avisos; motor no Singu) (N3:124) | Singu (carteira e rodízio) | RB-214 (pelo papel) | `validacao/n8n/N8N-N3.md:45` |
| Rodizio de Cliente (`HLPy1J1MZCaC3gDy`) | Sim | Chamado pelo BizProc de rodízio do Bitrix: troca o responsável de todos os contatos da empresa para o novo dono da carteira (também P02) | Token do Bitrix escrito num nó "Set" (N4:155); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Singu (carteira e rodízio) | RB-214 | `validacao/n8n/N8N-N3.md:247`; `validacao/n8n/N8N-N4.md:55` |

## Fluxos fora da jornada

Não executam passo P01–P45: infraestrutura, catálogo de fornecedor (base do P07, mas não é passo), RH/DP, monitoramento, testes, vazios e cópias. Formato: nome · id · assunto (fonte).

**Faixa 171–237 (N3)**
- Graph Sync — GitHub Webhook · `MsApP0iJjEe7zEbr` · TI: atualiza o grafo do código (N3:26)
- Graph Sync — Heartbeat Monitor · `qWH83goQCASyCXJW` · infra, ativo; vigia um container já desativado; chave do Portainer escrita (N3:27)
- Health Guard → WhatsApp Alert · `9ItWH1gQZ873RQao` · alerta antigo, arquivado (N3:28; N5:60)
- HTTPS [importantes] · `SMnuQ01hl3WyG3bf` · utilitário de consulta ao Bitrix (N3:29)
- Infra Health Guard → WhatsApp Alert v2 · `KUt5IKW1On1fRcp1` · alerta de infraestrutura, ativo (N3:30)
- ING-ASIA-CATALOG · `VFUpORfuMJ9JrFGD` · catálogo Asia Import → Gifts, ativo (N3:31)
- ING-SPOT-SUPPLEMENTS · `bhoevJqxei1DsqGN` · catálogo SPOT, arquivado (N3:32; N5:61)
- Integração Dropbox · `VWrj0U4IzN5X9gAd` · teste (N3:36)
- KITS - ENRIQUECER DIMENSOES DIARIO · `TI1uvqVI1uRAKrMu` · catálogo (dimensão dos kits) (N3:37)
- Listar Fornecedores Bitrix24 · `0lT7o21N5DIOwBG6` · utilitário (N3:40)
- Listar itens - SPA - LALAMOVE LOG · `8HU3ogedEkhFcCLF` · utilitário, arquivado (N3:41; N5:64)
- mantem bitrix atualizado · `CRQUvluvNo6GxnUy` · cópia local de empresas/contatos do CRM (N3:44)
- My workflow 17 · `XAXfSNnEqpVsUMNe` · migração de contatos, arquivado (N3:47; N5:66)
- My workflow 18 · `uMuA4usgxvWiZzEJ` · teste de chat, arquivado (N3:48; N5:67)
- My workflow 19 · `fWSK46Xccr4w5BKHvHpmU` · teste, arquivado (N3:49; N5:68)
- My workflow 20 · `s4Rn5Rf2GOvapAKM` · vazio, arquivado (N3:50; N5:69)
- My workflow 9 · `wT7IbESouyqwc7vz` · teste de carga, arquivado (N3:52; N5:71)
- Normalizador - Endereço, Telefone e E-mail · `a4a4eXQ7A8Tpq9Zs` · migração única do cadastro do Singu (N3:57)
- notificação-lanche · `qoDmKHa9pZaSVTOB` · comunicado interno (lanche) (N3:61)
- [OBSOLETO] Atualiza Bitrix · `srPSiM9JF7UFKWa3` · catálogo legado no Bitrix (N3:68)
- OC Sync - Fluxo 2 - UPDATE · `yxQ5ISV1LNuP4sNS` · vazio, arquivado (N3:69; N5:73)
- PG14-PGSS-Semanal-vs-Baseline · `e3AW8YXwkxCZ4zQY` · desempenho do banco, ativo; alerta vai a receptor desligado (N3:73, :286)
- privilege-monitor-n8n-app · `ycViXARI9mjkhMIZ` · segurança do banco, ativo, nós sem ligação (N3:75)
- Probe login QA Visual — Zapp Web V2 · `vKf5qmSq4YkU6mH9` · teste com número de exemplo (N3:76)
- Processa dados transportadoras · `iwKxZtGhSkn3bsCR` · cadastro de transportadoras raspadas, ativo (Singu; RB-155) (N3:78)
- QA Imagens → WhatsApp Alert · `GUrT80mZiC6d4dRD` · qualidade do catálogo, arquivado (N3:82; N5:74)
- QA Imagens → WhatsApp Alert v2 · `yAWR9a1Oqqi0oKVp` · produtos sem imagem, ativo, número de destino de exemplo (Gifts; RB-036) (N3:83)
- QR Alert — wpp2 reconexao automatica · `vkRITWzEp6cWAGuY` · infra do WhatsApp (N3:84)
- Repescagem fornecedores não encontrados · `d4VGpGk0U9qPde3m` · descoberta de fornecedor pelo Instagram (Lux → Singu; RB-153) (N3:91)
- Responde Mensagem ChatBot Joaquim · `FSWHWFqpjZpgnkho` · protótipo de bot de RH (N3:92)

**Faixa 238–305 (N3 anexo / N4)**
- Resumo Diario Executivo · `E43RsmD1ar10Brdg` · painel da diretoria por WhatsApp, ativo com erro em 05 e 06/12 (RB-152) (N3:245; N4:53)
- 🛡️ SENTINELA · `X321DVl9iOc72YxW` · monitoramento de colaboradores, ativo, erro em 04/12 (RB-192) (N3:251; N4:59)
- Sentinela - Alerta Diretoria (Bitrix24) · `V3kmX2xxOtV6FO0m` · torna o PDF público e manda à diretoria (N3:252; N4:60)
- Sincronizar Nome CRM Bitrix → Singu · `6RfQ7bueUChJ4x81` · migração única de nome de empresa (N3:254; N4:62)
- 🏷️ SKUs Metal → Bitrix24 (Variantes) · `9Xdmjgz49yVWGBlq` · vazio, arquivado (N4:34; N5:76)
- SÓ MARCAS - ATUALIZAÇÃO ESTOQUE + PREÇO · `6rLiyPPDKrqYqCxu` · catálogo (N3:258; N4:66)
- SÓ MARCAS - GESTÃO DE PRODUTOS · `GxHE7tqSpgO0Yi33` · catálogo, ativo, OK 05–06/12 (N3:259; N4:67)
- SÓ MARCAS - IMAGENS → CLOUDFLARE · `AycxjHM386INNvIB` · imagens do catálogo, ativo (N3:260; N4:68)
- SPOT - ATUALIZAÇÃO ESTOQUE · `xOzV2EOv3uJUgKyJ` · catálogo (N3:261; N4:69)
- SPOT - ATUALIZAÇÃO PREÇOS · `8Cjg3eY2neYBH4Yb` · catálogo, ativo, 24×/dia acima do teto da SPOT (RB-075) (N3:262; N4:70)
- SPOT - Atualiza Estoque · `88ktOZEvWZiDLw7b` · catálogo antigo, arquivado (N4:35; N5:77)
- SPOT - Atualiza Estoque teste · `fssNdowvlZ6QTYxv` · teste, arquivado (N4:36; N5:78)
- SPOT - Automation Final [BACKUP] · `XHgsNFM8u83RB2Cc` · backup, arquivado, com nó que apaga a tabela bruta (N4:37; N5:79)
- SPOT - GESTÃO DE PERSONALIZAÇÃO · `1uKqFK3xbAWf8ycU` · técnicas de gravação → Gifts, ativo, mensal (N3:264; N4:72)
- SPOT - GESTÃO DE PRODUTOS · `AF0p45RVqCQZvGTC` · carga completa SPOT; desativa ausentes sozinho (N3:265; N4:73)
- SPOT - IMAGENS → CLOUDFLARE · `QZRw79pFFf4oIjeY` · imagens do catálogo, ativo (N3:266; N4:74)
- SPOT - VERIFICA CATEGORIA · `yzbrG1yYzPGyAsEMrDU2p` · categoria do catálogo, arquivado (N4:38; N5:80)
- SPOT - VÍDEOS VIMEO - STRICKER UE · `nXxtYpg9b3ZDJkUj` · só conta a fila de vídeos (N3:267; N4:75)
- Sync imagens b24 · `zjzXYNA8czqGEHp4` · imagens do Gifts → catálogo do Bitrix (N3:270; N4:78)
- 🔄 Sync Produtos Supabase → Bitrix24 · `5wtMX4HiIxTrU8Ek` · catálogo do Gifts → Bitrix; usa o custo como preço quando a venda é zero (N3:272; N4:80)
- testando cron · `E11m2OWvPzRTlo9ANU7TV` · vazio, arquivado (N4:41; N5:83)
- teste · `vq7M9WkjKETF2v6ek-tXt` · teste com "apagar imagens" pronto (N3:274; N4:82)
- teste sicoob · `vq6JOV3gnPd0FSEJ` · teste, ativo, responde "APPROVED" a qualquer chamada (N3:276; N4:84)
- [TOOL] Cadastro + Atualização Total · `mqkjNOVmTIY2KWiV` · catálogo legado em MySQL (N3:278; N4:86)
- 🤖 VALE RH - Chatbot Respostas · `93pjGYCXhwI3g369` · vale do colaborador (DP; RB-178, RB-192) (N3:282; N4:90)
- 📢 VALE RH - Disparo Dia 14 (08h) · `pmroZNBwExij3HF6` · vale (DP), ativo, agenda solta (RB-178) (N3:283; N4:91)
- ⏰ VALE RH - Lembrete 13h (Pendentes) · `dVv9SMcq6cQF0UXv` · vale (DP), ativo, agenda solta (RB-178) (N3:284; N4:92)
- ⏰ VALE RH - Lembrete FINAL 17h (Pendentes) · `TM7PEjxjEB7x0N5A` · vale (DP), ativo, agenda solta (RB-178) (N3:285; N4:93)
- Warroom Alert Receiver - Evolution DB · `7TKqw24E4qDgQjg7` · receptor de alertas, desligado (N3:286; N4:94)
- Worker - Atualiza convesation_db · `hbFk66VdfCqcGp7R` · cópia de conversas, gravação solta (N3:289; N4:97)
- XBZ - ATUALIZAÇÃO ESTOQUE + PREÇO · `SpZvCTsP9yR6ULG3` · catálogo (N3:293; N4:101)
- XBZ - GESTÃO DE PRODUTOS · `fHFf2KFBKSx8ov7S` · catálogo, ativo, erro em 05 e 06/12 (N3:294; N4:102)
- XBZ - GET Product List · `yFC8EWjEaehilt5B` · catálogo legado em MySQL, arquivado (N4:43; N5:85)
- XBZ - IMAGENS → CLOUDFLARE · `zGewsy5SyGFjlZZy` · imagens do catálogo, ativo (N3:295; N4:103)
- zapp-health-guard → WhatsApp Alert · `Bu1K5GpgSn2bStKc` · alerta do Zapp, ativo (N3:296; N4:104)
- ZAPP Media Downloader · `2xGCoqegPF67RL9v` · mídia do WhatsApp (N3:297; N4:105)
- ZAPP - Media Download Worker · `nlgqIGlkWMOby4Yj` · versão anterior do de cima (N3:298; N4:106)
- ZAPP Media Queue Health Monitor · `kfNDIcAZ3ldGnY5V` · saúde da fila de mídia (N3:299; N4:107)
- 🔔 Zapp Webb — Alerta Crítico Externo (Bitrix24) · `sFRtJ9LcyqlLq0xr` · alerta do Zapp (N3:300; N4:108)

**Só no N5**
- cerebro-daily-digest · `PVjTjzvFcdxFCl46` · resumo dos agentes de TI, ativo, erro em 05 e 06/12 (N5:43)
- Cleanup Backups EVO-N8N Fix 20260816 · `cleanup-evo-bkp-20260816` · faxina do banco do n8n, ativo e sem função (N5:44)
- celcoin · `mu4akE4IEJuRCjf2` · teste do sandbox Celcoin, arquivado (N5:51)
- credenciais · `v8zVLnv7VD0ZWxWX` · teste de chat, arquivado (N5:53)

**Citados só de passagem (não descritos nestes relatórios; ver a extração do N1/N2):** posição 85 `C4cDOJa4GfUFw0oz` (CALC - Vendas Mensais), 86 `B5ugdCvEJ1pyKAEO` e 170 `67dWSoWEPUGTX5mA` (Graph Sync — Dispatcher), usados como âncora de ordem (N4:5); por nome, sem id: "[3] Fluxo Buscador - Cadastra cliente e empresa" (N3:250), "Atualiza Tracking Painel" (N3:279), "Extrair - Transportadoras" e "Atualiza registro Bitrix com imagem" (N3:78), "Atualizar Status Pedidos SPOT" (N5:40). O "nfe-financeiro" citado na N3:56 é o próprio `Nota Fiscal - Painel Financeiro` (P36).

## Números e achados gerais

**Totais do n8n (conferência do N5)**
- **305 fluxos: 137 ativos, 117 desligados, 51 arquivados** (`validacao/n8n/N8N-N5.md:141`).
- Cobertura: 0 fluxo sem relatório; combinações N1: 84, N2: 58, N3: 22, N3+N4: 58, N3+N5: 17, N4+N5: 10, N5: 25, N2+N3: 26 e outras (`validacao/n8n/N8N-N5.md:451`).
- Faixa 171–237: 67 fluxos — 24 ativos, 27 desligados, 16 arquivados; 34 dependem do Bitrix (11 ativos); 44 têm segredo escrito no fluxo (14 ativos) (`validacao/n8n/N8N-N3.md:9`).
- Faixa 238–305: 68 fluxos — 32 ativos, 36 inativos (10 arquivados); só 9 ativos rodaram entre 04 e 06/12 (`validacao/n8n/N8N-N4.md:15`).
- N5: 51 lidos — 14 sem dono (5 ativos), 36 arquivados e 1 achado na conferência (`validacao/n8n/N8N-N5.md:13`).

**Este arquivo**
- 160 fluxos distintos descritos no N3, N4 e N5 (67 + 68 + 25 só do N5). **87 na jornada** e **73 fora da jornada**. Linhas por passo: P01 7 · P03 2 · P05 3 · P10 1 · P14 1 · P15 1 · P16 1 · P18 1 · P19 3 · P20 1 · P22 6 · P23 7 · P24 2 · P25 1 (repete P26) · P26 6 (1 repete P35) · P27 6 · P28 1 · P34 1 · P35 1 · P36 7 · P38 4 · P39 1 · P40 8 · P44 15 · P45 2.
- Passos sem nenhum fluxo nestes relatórios: P02 (só citado em P45), P04, P06, P07 (o catálogo que alimenta o orçamento ficou "fora"), P08, P09, P11, P12, P13, P17, P21, P29, P30, P31, P32, P32b, P33, P37, P41, P42, P43.
- Situação ativa dos 87: 38 ativos (alguns só rodam como sub-fluxo), 32 desligados, 17 arquivados.
- Cartão: o plano cita o fluxo em 32; só "pelo papel" em 30; sem cartão em 25 (15 deles da premiação de vendas, P44).

**Padrões de defeito transversais**
- **Webhook sem assinatura/senha** — qualquer um que saiba o endereço dispara: 16 fluxos da faixa 238–305 e o endereço público de upload da versão em execução do Sentinela (`validacao/n8n/N8N-N4.md:183`); `Cancelar Corrida Lalamove`, `Cancelar Pedido SPOT`, `Cancelar Pedido XBZ` e `Captação de lead - Linkedin` também (`validacao/n8n/N8N-N5.md:39-42`).
- **"Aprova" qualquer chamada:** `webhook - asaas` e `teste sicoob`, ambos ativos, respondem "APPROVED" (`validacao/n8n/N8N-N3.md:18`; `validacao/n8n/N8N-N4.md:18`).
- **Falso sucesso:** `Cancelar Corrida Lalamove` trata 409/401/500 como cancelado; `Cancelar Pedido XBZ` aceita 200 sem status "CANCELADO" (`validacao/n8n/N8N-N5.md:14-15`).
- **UPDATE sem filtro:** `PIX - Validacao` valida todas as chaves PIX quando valida uma (`validacao/n8n/N8N-N3.md:10`, `:74`).
- **Apaga em vez de marcar / nós de apagar em massa prontos:** NF cancelada apagada do banco (`validacao/n8n/N8N-N3.md:55`); `teste` com "apagar imagens de quase todos os produtos" (`validacao/n8n/N8N-N3.md:274`); «Criar Produto4» do backup SPOT apaga a tabela bruta (`validacao/n8n/N8N-N5.md:79`); nó solto do `worker - formata mensagem` apaga o histórico (`validacao/n8n/N8N-N4.md:100`).
- **Segredo escrito no nó** (só o tipo): 44 dos 67 da faixa 171–237 (`validacao/n8n/N8N-N3.md:9`), com 6 códigos de webhook do Bitrix diferentes e segredos guardados em tabela lida com chave fraca (cookies da Lusha/LinkedIn, tokens das 3 contas Bling, token do Cloudflare) (`validacao/n8n/N8N-N3.md:219`); na faixa 238–305, 8 chaves de acesso total ao banco escritas em texto e token do Bitrix em ~30 fluxos (`validacao/n8n/N8N-N4.md:22`); a mesma chave + segredo de **produção** da Lalamove em 9 fluxos, 6 ativos (`validacao/n8n/N8N-N5.md:120`); chave privada e certificado de produção do Banco Inter num fluxo arquivado (`validacao/n8n/N8N-N3.md:12`). **Arquivar não protege o segredo** (`validacao/n8n/N8N-N5.md:20`).
- **URL de teste / homologação / número de exemplo em produção:** Jamef na API de homologação dentro do `Painel Cotação Sync` (`validacao/n8n/N8N-N3.md:71`); `QA Imagens v2` e `Probe login QA` com destino de exemplo (`validacao/n8n/N8N-N3.md:76`, `:83`); protótipo do Banco Inter misturando sandbox e consulta de saldo em produção (`validacao/n8n/N8N-N5.md:62`).
- **Meses e ano fixos no código:** `Inserir Vendas no Banco + Update`, `Sync Aprovação → Atualizar Planilhas` e `Sync Contas a Pagar` (este já perde dezembro) (`validacao/n8n/N8N-N3.md:15`; `validacao/n8n/N8N-N4.md:19`).
- **Nós soltos e agendas desligadas da sequência:** `privilege-monitor` (`validacao/n8n/N8N-N3.md:75`); a agenda do dia 14 dos 3 fluxos do vale não está ligada — só rodam se alguém clicar (`validacao/n8n/N8N-N4.md:17`); prêmio por empresa nunca entra no `Resultado Final 18 horas` (`validacao/n8n/N8N-N4.md:51`); caminho do pedido XBZ por nó desativado (`validacao/n8n/N8N-N4.md:65`); conferência de pagamento duplicado solta no retorno do Inter (`validacao/n8n/N8N-N3.md:288`); `PG14-PGSS` manda alertas a um receptor desligado (`validacao/n8n/N8N-N3.md:286`).
- **Versão em execução ≠ rascunho salvo:** 10 ativos no anexo do N3 (`validacao/n8n/N8N-N3.md:239`), 3 na faixa 171–237 (`validacao/n8n/N8N-N3.md:306`), 7 na faixa do N4 (`validacao/n8n/N8N-N4.md:9`), mais `Cancelar Pedido SPOT` e `Captação de lead - Linkedin` (`validacao/n8n/N8N-N5.md:40`, `:42`). Efeito real: `SPOT - ATUALIZAÇÃO PREÇOS` roda 24×/dia, acima do teto de 22 da SPOT (`validacao/n8n/N8N-N3.md:262`).
- **Ativos falhando ou sem efeito:** `Resumo Diario Executivo` e `XBZ - GESTÃO DE PRODUTOS` com erro em 05 e 06/12 (`validacao/n8n/N8N-N3.md:245`, `:294`); `cerebro-daily-digest` com erro (`validacao/n8n/N8N-N5.md:43`); `Cleanup Backups` sem função (`validacao/n8n/N8N-N5.md:44`); `Integração Bitrix24 com API de 2 Fornecedores` vazio (`validacao/n8n/N8N-N3.md:14`); 17 ativos sem execução vista em 04–06/12 (`validacao/n8n/N8N-N4.md:198`). O histórico guarda só ~2 dias: "nenhuma execução" não prova que o fluxo parou (`validacao/n8n/N8N-N3.md:5`).
- **IA chamada direto (Gemini/OpenAI), fora do Fator X:** prospecção, workers de conversa, importação de contatos e Sentinela (`validacao/n8n/N8N-N3.md:125`).
- **Dependência de cookie de sessão humano** em vez da API contratada (Lusha, LinkedIn, LeadContact) (`validacao/n8n/N8N-N3.md:89`; `validacao/n8n/N8N-N5.md:106`).
- **Comunicação pelo bot do Bitrix** em vez do Zapp, em fluxos ainda ativos e nas campanhas (`validacao/n8n/N8N-N5.md:105`); fluxos de processo mexidos depois do congelamento do Bitrix (`validacao/n8n/N8N-N3.md:131`).
- **Informação saindo do sistema:** o alerta do Sentinela torna o PDF público ("qualquer pessoa com o link") (`validacao/n8n/N8N-N3.md:126`, `:252`).
- **Contradições com o dono** (vale o dono): N3 §4 (`validacao/n8n/N8N-N3.md:117-134`), N4 §4 (`validacao/n8n/N8N-N4.md:133-142`), N5 §4 (`validacao/n8n/N8N-N5.md:100-106`) — proposta 15 × 7 dias, rodízio anual × regra de 6 meses, NF apagada, premiação diária só ao 1º colocado × manual, aprovação "por e-mail" × no sistema.
