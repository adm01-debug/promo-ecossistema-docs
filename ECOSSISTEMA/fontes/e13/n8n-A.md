# n8n-A — Fluxos do n8n (relatórios N1 e N2) por passo da jornada do pedido

> Extração para o manual v1.3, 06/12/2026. Fonte: `validacao/n8n/N8N-N1.md` (posições 1–85 da lista completa de 305, com arquivados) e `validacao/n8n/N8N-N2.md` (posições 86–170 da lista de **não arquivados**). Cartões: `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md`. Passos: `capitulos/03-JORNADA-DO-PEDIDO.md:60-108`. Só leitura; nada foi executado no n8n.
>
> **Como ler.** "N1-12" = fluxo da posição 12 do relatório N1 (mesma notação do plano de replicação). Cada fluxo tem **uma linha completa** no passo principal; nos outros passos que ele toca aparece uma linha curta "linha completa em Pnn". Coluna RB: **cita** = o plano cita o fluxo; "função" = o cartão cobre o que o fluxo faz, mas o plano não cita o fluxo; "sem cartão — NÃO VERIFICADO" = nenhum cartão achado. Segredos, caminhos aleatórios de webhook e hosts internos não são copiados (`<mascarado>`). Contradições C1–C11 = `N8N-N1.md:168-182`.

## P01

*ICP / achar e cadastrar a empresa* — 22 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-2 · [1.1] Fluxo buscador - processa conversa (`z5G4DSjxjlul4tXU`) | ativo | Lê a conversa inteira do WhatsApp no banco da Evolution e a IA devolve nome do cliente e da empresa (captação pela conversa, "P01-b"). | Dois nós soltos de teste; um deles («busca contato2») tem token de webhook do Bitrix escrito no nó. | Zapp (conversa) + Fator X (IA) + Singu (cadastro) | RB-031 (cita N1-2) | `validacao/n8n/N8N-N1.md:27` |
| N1-4 · [1] Fluxo Buscador - identifica nomes (`YGCOrB4cOEZH1iSc`) | inativo | Laço a cada 2 h: um contato não lido por vez; chama a busca por nome e o fluxo N1-2; se a IA achou nome/empresa chama o N1-9 (cadastra no Bitrix) e marca como lido. | Um nó grava um id de contato fixo no código. | Zapp + Fator X → Singu | RB-031 (função; o cartão cita N1-2, 6, 7, 9, não este) | `validacao/n8n/N8N-N1.md:29` |
| N1-5 · [1] Fluxo Buscador - identifica nomes copy (`m22Y5xYFtfVw3RWM`) | inativo | Versão maior do N1-4: procura também a conversa na tabela Chat da Evolution, corrige o telefone pelo 9º dígito e trata 4 casos antes de cadastrar. | Duplicado do N1-4 (lista de duplicados, `validacao/n8n/N8N-N1.md:253`). | Zapp + Fator X → Singu | RB-031 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:30` |
| N1-6 · [2] Fluxo Buscador - registra (`BZ4Vty0a6podtFnG`) | ativo | Busca/cria contato e empresa no Bitrix (contato sem nome entra como "nome não identificado") e anota em planilha. | QUEBRADO: o gatilho não está ligado a nenhum nó e os nós usam dados de nós "busca conversa" e "IA" que não existem neste fluxo; token Bitrix em 10 nós. | Singu (desligar no n8n) | RB-031 (cita N1-6) | `validacao/n8n/N8N-N1.md:31` |
| N1-7 · [3.1] Worker - Acha empresa com mesmo nome (`RVR1OprHeJ6pEZfx`) | ativo | IA (OpenAI) tira os 2 nomes principais e escolhe a empresa parecida num espelho de teste; devolve o id do Bitrix ou "não encontrado". | Duplicidade decidida por IA pelo nome, sem CNPJ; nó solto que apaga empresas duplicadas na tabela; IA chamada fora do Fator X (C7). | Singu (motor de duplicados) + Fator X | RB-031 (cita N1-7) | `validacao/n8n/N8N-N1.md:32` |
| N1-9 · [3] Fluxo Buscador - Cadastra cliente e empresa (`eL8YlBVX6Ws8dTMe`) | ativo | Procura a empresa no Bitrix pelo nome; se não acha, pergunta ao N1-7; se ainda não acha, cria a empresa (tipo cliente) e o contato (telefone buscado em 5 formatos). | Cria empresa só com o nome dito na conversa, sem CNPJ (C6); token Bitrix em 8 nós. | Singu | RB-031 (cita N1-9) | `validacao/n8n/N8N-N1.md:34` |
| N1-34 · 🔄 Atualizar Dados Empresas CNPJJá — Singu (`zfnFMxHadmaVbTyU`) | inativo | A cada 2 h pega empresas pendentes no Singu, valida o CNPJ, consulta o CNPJá e grava dados da Receita, endereço, telefones, e-mails e CNAEs; marca "normalizada". | Apaga endereço duplicado; chaves do Supabase do Singu, do CNPJá e do Sintegra escritas no nó «⚙️ Credenciais»; está desligado e o Singu não chama o CNPJá sozinho. | n8n motor → Singu | RB-051 (função; o cartão cita N1-44..46, 68, 36) | `validacao/n8n/N8N-N1.md:59` |
| N1-36 · Atualiza registro Bitrix com imagem (`AVbpizeRsocL6q8I`) | ativo | Se veio CNPJ chama o fluxo de CNPJá; baixa o logo achado fora, sobe no Drive do Bitrix e grava como logo da empresa. | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Singu (logo da empresa, DD-38) | RB-051 (cita N1-36) | `validacao/n8n/N8N-N1.md:61` |
| N1-43 · Automação bitrix/planilhas - fornecedores (`0ZBzxclsifUm69hD`) | ativo | Para cada site de uma planilha, raspa (Apify) Instagram/Facebook/LinkedIn/site, a IA (Gemini) extrai CNPJ, telefones, redes e logo; sem nome parecido, cria a empresa como fornecedor no Bitrix. | Token do Apify escrito na URL de 7 nós; IA chamada fora do Fator X (C7); cria empresa no Bitrix, não no Singu (C6). | Lux (descobre) → Singu | RB-153 (cita N1-43) | `validacao/n8n/N8N-N1.md:68` |
| N1-44 · Automatização CNPJá - EMPRESAS(CLIENTES) (`dDJ3DFOIjE0ClNkz`) | ativo | Busca no CNPJá até 1.000 empresas por filtros (CNAE, porte, situação, natureza, capital) e cria no Bitrix como cliente as que não têm igual (nome, telefone ou endereço); 1 por minuto. | Chave do CNPJá escrita no nó «Tratamento dos Dados Webhook»; webhook sem autenticação; cria no Bitrix (C6); editado em 04/11. | Lux → Singu | RB-051 (cita N1-44) | `validacao/n8n/N8N-N1.md:69` |
| N1-45 · Automatização CNPJá - FORNECEDORES (`xCQes9xfiBZLImJ3`) | ativo | Mesmo motor do N1-44 para fornecedores (categoria de fornecedores do Bitrix, lista SPA 1320). | Chave do CNPJá no nó «Tratamento dos Dados Webhook»; nós de teste soltos (um cria contato de exemplo); webhook sem autenticação. | Lux → Singu; homologação no Supply | RB-051 (cita N1-45) | `validacao/n8n/N8N-N1.md:70` |
| N1-46 · Automatização CNPJá - TRANSPORTADORA (`B0aOeyf5oiHgensh`) | ativo | Mesmo motor para transportadoras (lista SPA 1324). | Cadastra a transportadora na categoria dos fornecedores, sem papel próprio (C11, contra DD-03); chave do CNPJá no nó; webhook sem autenticação. | Lux → Singu (rotas no Loggi) | RB-051 (cita N1-46); RB-155 (papel transportadora) | `validacao/n8n/N8N-N1.md:71` |
| N1-47 · Automatização de CNPJ (`3jlQlyxocmFmWBi1`) | inativo | Primeira versão do N1-44 (lotes de 10–20, procura só pelo nome). | Nós de teste com telefone e endereço fixos; chave do CNPJá no nó; substituído pelo N1-44. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:72` |
| N1-82 · 🏢 Cadastrar Empresas via CNPJ Já (`6tTxNL74jnA6pxZD`) | inativo | Formulário: lista de CNPJs ou um CNAE (até 1.000); valida, confere se já existe no Singu, consulta o CNPJá, filtra capital social mínimo e grava no Singu. | Chaves do Supabase do Singu e do CNPJá escritas no nó «⚙️ Credenciais». | n8n motor → Singu (busca por CNAE no Lux) | RB-051 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:107` |
| N2-90 · Comparação Planilha Sicoob com Banco Singu (`4GjuJTwl10M1oT9W`) | inativo | Casa os PACs Sicoob do Singu com a planilha oficial (CNPJ → nº coop + PAC + UF → nome) e corrige empresa, endereço, telefones e e-mails. | Apaga o endereço e regrava o da planilha; chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (DD-68) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N2.md:29` |
| N2-91 · Comparação Planilha Sicredi com Banco Singu (`P6gdryULwG6tOzVS`) | inativo | Mesmo da N2-90 para o Sicredi, atualizando só o que mudou. | Chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (DD-68) | sem cartão — NÃO VERIFICADO | `validacao/n8n/N8N-N2.md:30` |
| N2-110 · [DESATIVADO] Busca conversas (`OdDPE7XVvdPlgKYG`) | inativo | A cada 20 s pegava uma conversa não lida, lia o WhatsApp no banco da Evolution, a IA achava nome e empresa e criava empresa e contato no Bitrix. | Cria empresa com o nome achado pela IA; chave da API da Evolution em 4 nós; antecessor do "Fluxo buscador". | Zapp registra a conversa, Singu cadastra (DD-45, DD-72) | RB-031 (função; o cartão cita N1-2, 6, 7, 9) | `validacao/n8n/N8N-N2.md:49` |
| N2-122 · Enriquecer Empresas - Site e Redes Sociais (Firecrawl) (`TXIGuW7DTNVaP0MA`) | inativo | Para empresas do Singu acha o site (busca no Google), raspa (Firecrawl) e grava as redes sociais. | Chaves do Supabase do Singu, Firecrawl e Serper escritas no nó «Configuracoes». | Lux → Singu (DD-46) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-153/RB-157) | `validacao/n8n/N8N-N2.md:61` |
| N2-134 · Extrair fornecedores - instagram (`085vARBUIhnJn9nn`) | inativo | Raspava perfis do Instagram num servidor de terceiro com a sessão logada de uma conta; a IA (Gemini) achava contato e ramo; criava empresa no Bitrix. | Cookie de sessão do Instagram e chave do Gemini escritos nos nós; servidor de terceiro (<mascarado>); IA fora do Fator X. | Lux → Singu (DD-46) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-157) | `validacao/n8n/N8N-N2.md:73` |
| N2-135 · Extrair - Transportadoras (`1RARiRWU7jgi7tcp`) | ativo | Todo dia enche uma fila com páginas de transportadoras pedidas a um servidor de terceiro e processa por sub-fluxo, gravando num Postgres próprio. | Erro todo dia (05/12 e 06/12); servidor de terceiro (<mascarado>) chamado por http sem TLS e sem autenticação. | Singu (dono das transportadoras) com busca no Lux | RB-155 (cita N2-135) | `validacao/n8n/N8N-N2.md:74` |
| N2-157 · Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) | inativo | Toda segunda usa os melhores clientes como semente na Lusha, acha 25 empresas parecidas com decisores e cria negócio no Bitrix. | Chave da API Lusha nos nós; cria negócio direto no CRM (contra DD-46). | Lux → Singu → Champions | RB-153 (função: Lusha pela API oficial; o plano não cita este fluxo) | `validacao/n8n/N8N-N2.md:96` |
| N2-163 · Normalizador - Endereço, Telefone e E-mail (`a4a4eXQ7A8Tpq9Zs`) | inativo | No Singu formata o CNPJ, normaliza endereços, telefones e e-mails e migra dados dos campos antigos para tabelas próprias (manutenção do cadastro). | Chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (rotina interna) | sem cartão — NÃO VERIFICADO (o plano agrupa "N2-160–164" em NF, faixa que inclui este fluxo por engano) | `validacao/n8n/N8N-N2.md:102` |
| N1-68 · Busca dados cadastrais (`h6k3t9tcXuiOoV9B`) — linha completa em P15 | ativo | Completa a empresa com os dados da Receita no cadastro. | ver P15 | Singu | RB-051 (cita N1-68) | `validacao/n8n/N8N-N1.md:93` |

## P02

*Carteira* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-159 · Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) — linha completa em P45 | inativo | Redistribui os clientes inativos entre os consultores. | ver P45 | Singu (carteira e rodízio) | RB-214 (função; o cartão cita o rodízio do N3) | `validacao/n8n/N8N-N2.md:98` |

## P04

*Lead pelo site* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) — linha completa em P07 | ativo | O plano trata a chamada como pedido de orçamento do site (lead). | ver P07 | Gifts → Champions (DD-01) | RB-032 (cita N2-142) | `validacao/n8n/N8N-N2.md:81` |

## P06

*Oportunidade* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-157 · Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) — linha completa em P01 | inativo | Cria negócio "[LOOKALIKE]" na etapa inicial do CRM. | ver P01 | Lux → Singu → Champions | RB-153 (função: Lusha pela API oficial; o plano não cita este fluxo) | `validacao/n8n/N8N-N2.md:96` |

## P07

*Montar orçamento* — 3 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-101 · Criar SPA COT COMERCIAL GRAVAÇÃO (`zyJspvR9Spjt77Wx`) | ativo | Do orçamento comercial (SPA 2018) cria uma cotação de gravação por gravadora marcada, com produto, quantidade, valor e arquivos de arte. | Nenhum defeito de lógica apontado (sem gravadora para com aviso); token Bitrix em 4 nós. | Supply (cotação de gravação) + Gifts (preço de gravação) | RB-040 (cita N2-101) | `validacao/n8n/N8N-N2.md:40` |
| N2-103 · Criar SPA Orçamento Comercial (`asqVTdQraBBryDwB`) | ativo | Cria uma cotação de produto por fornecedor (principal e secundários) marcado no orçamento. | Nenhum defeito apontado; token Bitrix em 4 nós. | Gifts (preço/fornecedor) ou Supply (fornecedor fora do catálogo, DD-60) | RB-040 (cita N2-103) | `validacao/n8n/N8N-N2.md:42` |
| N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) | ativo | Recebe o orçamento da loja Gifts Store, cria/atualiza o orçamento no Bitrix com a gravação somada ao preço unitário, anexa o PDF e cria um card de gravação por produto. | Responsável por lista fixa de 7 vendedores (senão o usuário 1); apaga os cards de gravação antigos ao atualizar; desconto no preço e como taxa (desconto duplo: NÃO VERIFICADO). | Gifts → Champions (DD-01) | RB-032 (cita N2-142) | `validacao/n8n/N8N-N2.md:81` |

## P10

*Proposta* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) — linha completa em P07 | ativo | Orçamento pronto, com PDF, chega ao CRM. | ver P07 | Gifts → Champions (DD-01) | RB-032 (cita N2-142) | `validacao/n8n/N8N-N2.md:81` |

## P13

*Decisão* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) — linha completa em P16 | ativo | Só pega o pedido depois que o cliente aprovou (link de aprovação na planilha). | ver P16 | Champions (P13–P14) → Finance (P16) | RB-023 (cita N1-22); RB-009 (planilhas com meses fixos) | `validacao/n8n/N8N-N1.md:47` |

## P14

*Converter em pedido* — 2 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-99 · Criar Abas Mensais - Planilhas Comerciais (`INntZCn7dGpm9UR4`) | ativo | Em 12 planilhas (Comercial 01–09, Pagamento Diário, Ordens de Compra, Controle de Vendas) clona a aba-modelo do mês onde o pedido é registrado. | A agenda mensal não está ligada a nada (só roda pelo botão); planilha como fonte de dado mestre (DD-07). | Champions, Finance, Supply (as planilhas somem) | RB-151 (cita N2-99) | `validacao/n8n/N8N-N2.md:38` |
| N2-150 · Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) | ativo | A cada 5 min (dias úteis) lê a planilha de vendas e grava pedidos novos e ordens de compra alteradas no banco dos painéis da VPS. Roda de verdade. | Abas do mês ("Novembro"/"Dezembro" de 2026) escritas no código: para em janeiro; planilha como fonte do pedido. | Champions (pedido) e Supply (OC) | RB-151 (cita N2-150); RB-141 | `validacao/n8n/N8N-N2.md:89` |
| N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) — linha completa em P16 | ativo | Junta sub-pedidos (C-537-1, C-537-2 → C-537) e soma o valor. | ver P16 | Champions (P13–P14) → Finance (P16) | RB-023 (cita N1-22); RB-009 (planilhas com meses fixos) | `validacao/n8n/N8N-N1.md:47` |

## P15

*Cadastro* — 5 fluxo(s) com linha completa, 2 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-12 · Adicionar Dados da Empresa no Negocio (`7RmmgYzS3Fe9aEkp`) | ativo | Lê CNPJ, razão social, IE e endereço da empresa no Bitrix, copia para o negócio e comenta na linha do tempo. | Copia o cadastro para o pedido (o alvo guarda só `singu_empresa_id`); token Bitrix em 3 nós. | Champions lendo o Singu | RB-045 (cita N1-12) | `validacao/n8n/N8N-N1.md:37` |
| N1-68 · Busca dados cadastrais (`h6k3t9tcXuiOoV9B`) | ativo | Botão da empresa no Bitrix: valida o CNPJ, consulta o CNPJá e grava os dados da Receita (campos de cliente ou de fornecedor/transportadora); CNPJ inválido vira comentário. | Chaves do Sintegra, do CNPJá e código do webhook Bitrix escritos nos nós «Variávies-Api-Token»/«Variávies-Api-Token1»; webhooks sem autenticação; mesmos caminhos dos N1-69 e N1-70. | Singu | RB-051 (cita N1-68) | `validacao/n8n/N8N-N1.md:93` |
| N1-69 · Busca dados cadastrais (`ifHhkfq7r2h6kfEE`) | inativo | Versão anterior do N1-68 (outro mapa de campos para fornecedor/transportadora). | Duplicado do N1-68 com o mesmo caminho de webhook; mesmas chaves escritas nos nós. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:94` |
| N1-70 · Busca dados cadastrais (`khB3rHpYOWL8ghud`) | inativo, arquivado | Terceira cópia do N1-68. | Duplicado, mesmo caminho de webhook; mesmas chaves escritas nos nós. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:95` |
| N1-74 · Buscar Empresa Endereço Entrega Diferente (`lLzyYXFO73fcRcS4`) | ativo | Quando a entrega vai para outro CNPJ: valida, consulta o CNPJá e grava no negócio razão social, IE, endereço e CEP do local de entrega; CNPJ inválido desmarca a opção e pede correção. | Chaves do Sintegra e do CNPJá escritas no nó «Variávies-Api-Token»; editado em 04/11 (C5). | Champions lendo o Singu; NF pelo Finance | RB-045 (cita N1-74) | `validacao/n8n/N8N-N1.md:99` |
| N1-34 · 🔄 Atualizar Dados Empresas CNPJJá — Singu (`zfnFMxHadmaVbTyU`) — linha completa em P01 | inativo | Completa o cadastro da empresa com os dados da Receita. | ver P01 | n8n motor → Singu | RB-051 (função; o cartão cita N1-44..46, 68, 36) | `validacao/n8n/N8N-N1.md:59` |
| N1-36 · Atualiza registro Bitrix com imagem (`AVbpizeRsocL6q8I`) — linha completa em P01 | ativo | Logo da empresa no cadastro. | ver P01 | Singu (logo da empresa, DD-38) | RB-051 (cita N1-36) | `validacao/n8n/N8N-N1.md:61` |

## P16

*Crédito* — 3 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) | ativo | A cada 3 min (dias úteis, 7h–19h) lê 9 planilhas dos vendedores e grava na fila de aprovação do Financeiro (Supabase da VPS) os pedidos aprovados pelo cliente; recusado pode ser reenviado. | Meses válidos ("Novembro", "Dezembro") fixos no código: em janeiro para de pegar pedidos; comando ao banco montado colando texto (quebra com aspas); editado em 01/12 (DD-24). | Champions (P13–P14) → Finance (P16) | RB-023 (cita N1-22); RB-009 (planilhas com meses fixos) | `validacao/n8n/N8N-N1.md:47` |
| N2-137 · Fluxo - CNPJ  - Escavador (`8BNE86U9aEWVZRYK`) | ativo | Do card de Crédito (SPA 2006) consulta no Escavador os processos judiciais do CNPJ e grava quantidade, links e os 3 primeiros. | O ramo "só 1 processo" grava na SPA 206 em vez da 2006; token do Escavador no nó «Tratamentos dos Dados do Candidato». | Finance (análise de crédito) | RB-022 (cita N2-137) | `validacao/n8n/N8N-N2.md:76` |
| N2-138 · Fluxo - DIrectdata (`i9dS4K0KFd9MWj2g`) | inativo | Consultava protestos do CNPJ na DirectData. | Incompleto: não grava o resultado; token DirectData na URL. | Finance (crédito) ou Supply (homologação) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-022) | `validacao/n8n/N8N-N2.md:77` |

## P18

*Separar itens* — 4 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-89 · Classificar Grupo Produto - SPA ITEM NEGOCIO (`YYJq1ecyXYZ7UCXa`) | ativo | Lê o grupo de produção do produto no catálogo do Bitrix e grava no item do negócio (SPA 2054): pronta-entrega liso, fabricado liso ou fabricado personalizado. | Item sem grupo só registra "grupo não encontrado" e passa em silêncio (contra DD-61); token Bitrix nos nós. | Champions (item herda o grupo do Gifts) → Supply | RB-038 (cita N2-89); RB-053 | `validacao/n8n/N8N-N2.md:28` |
| N2-112 · Distribuição Produtos por Filial (`k8C4mVxmd2M9R0UP`) | ativo | Abate do pedido principal (matriz) as quantidades pedidas por uma filial na SPA 2274 (Negócio Distribuído), tudo ou nada. | Segue ativo contra a DD-06 (entrega em filiais descartada). | Desligar enquanto valer a DD-06; depois Champions | não construir (plano §8, DD-06) | `validacao/n8n/N8N-N2.md:51` |
| N2-113 · Editar Quantidade Filial - Devolução para Matriz (`lHZJ8yXpJRn7c50f`) | ativo | Inverso da N2-112: devolve à matriz as quantidades da filial. | Ativo contra a DD-06. | Desligar (DD-06) | não construir (plano §8, DD-06) | `validacao/n8n/N8N-N2.md:52` |
| N2-124 · Envia Filial para Planejamento LOG (`8fwUZdsHk8iH86fs`) | ativo | Tira a filial da lista pendente da matriz (SPA 2274) e fecha a matriz quando todas foram ao planejamento. | Ativo contra a DD-06. | Desligar (DD-06) | não construir (plano §8, DD-06) | `validacao/n8n/N8N-N2.md:63` |

## P20

*Fechar O.S.* — 2 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-25 · Artes - Fechamento Concluído → Bitrix24 (`hqlpRaj8pIa19jjA`) | ativo | Chamado pelo sistema de Artes: lê o fechamento da O.S., manda mensagem ao vendedor pelo Bitrix e marca "enviado" (não reenvia). | Nenhum defeito de lógica apontado; webhook sem autenticação; token Bitrix no nó «Enviar Bitrix24». | Design (`os.fechada`) + aviso pelo Zapp + status no Champions | RB-068 (cita N1-25) | `validacao/n8n/N8N-N1.md:50` |
| N1-26 · Artes - Notificar Bitrix24 Novo Pedido (`SQM4YFnQijR9e8W4`) | ativo | Lê o pedido novo no Supabase da VPS e avisa, pelo bot do Bitrix, todos os usuários de Artes com papel de fechamento. | Recebe sem autenticação; token Bitrix e CLIENT_ID do bot no nó «Enviar Bitrix24». | Design (fila de O.S. ao receber o pedido) + Zapp | RB-056 (cita N1-26) | `validacao/n8n/N8N-N1.md:51` |
| N1-57 · Bitrix - Criar tarefas (`t0Dt1VySFA20yUeE`) — linha completa em P21 | inativo | Pedido com fechamento de O.S. (planilha de Fechamento) entra no cruzamento. | ver P21 | Supply (fila de compra) / Design | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regras R-16/R-17) | `validacao/n8n/N8N-N1.md:82` |

## P21

*Cotação* — 5 fluxo(s) com linha completa, 4 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-11 · Adiciona Fornecedores por Produto (`DqwSNx1R622y1FZ0`) | ativo | Lê o produto no catálogo do Bitrix e grava a lista de fornecedores dele no card de compras (SPA 2212). | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Gifts (fornecedores do produto) lido pelo Supply | RB-072 (cita N1-11) | `validacao/n8n/N8N-N1.md:36` |
| N1-57 · Bitrix - Criar tarefas (`t0Dt1VySFA20yUeE`) | inativo | A cada minuto cruzava a planilha de Ordens de Compra com a de Fechamento; pedido nas duas virava tarefa no Bitrix para um responsável fixo. | Responsável fixo no código; planilhas como fonte. | Supply (fila de compra) / Design | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regras R-16/R-17) | `validacao/n8n/N8N-N1.md:82` |
| N2-104 · Criar SPAs por Fornecedor (`cOJb7XtgZkSVG4Jx`) | ativo | Do card de cotação de compras (SPA 2212) cria uma cotação por fornecedor com ~20 campos, anexos e foto da variante. | Token Bitrix também dentro do código (nó «Preparar Dados» monta a URL da foto com o token). | Supply (mensagem pelo Zapp) | RB-072 (cita N2-104) | `validacao/n8n/N8N-N2.md:43` |
| N2-129 · Enviar Mensagem COT Fornecedor Compras (`huIFDMj81oH0FcoS4ctyV`) | ativo | Pede ao fornecedor, pelo WhatsApp comercial, estoque/preço com 1 de 8 textos-modelo e as imagens do card (SPA 2212). | Nenhum defeito de lógica apontado; envio pelo número comercial fora do Zapp. | Supply + Zapp | RB-073 (cita N2-129) | `validacao/n8n/N8N-N2.md:68` |
| N2-139 · Fluxo - Escavador - Fornecedor (`vP4nTiJtvS7yCrPG`) | ativo | Cópia da N2-137 para homologação de fornecedor (SPA 1806): processos judiciais do fornecedor antes de cotar/comprar. | Token do Escavador no nó (aqui o ramo de 1 processo está certo). | Supply (homologação) com resultado no Singu | RB-020 (cita N2-139) | `validacao/n8n/N8N-N2.md:78` |
| N1-76 · Buscar Fornecedores Compras Gravação (`ERfhZM2TwUTqSMus`) — linha completa em P32b | ativo | Lista de gravadoras no card de compras. | ver P32b | Supply lendo Singu (técnicas da empresa) e Gifts (técnicas e fotos) | RB-072 (cita N1-76) | `validacao/n8n/N8N-N1.md:101` |
| N1-77 · Buscar Fornecedores COT Gravação (`MqfcMjdHhMfkabOE`) — linha completa em P32b | ativo | Cotação de gravação externa. | ver P32b | Supply | RB-072 (o plano liga N1-77 a RB-040/072/073, §9) | `validacao/n8n/N8N-N1.md:102` |
| N2-103 · Criar SPA Orçamento Comercial (`asqVTdQraBBryDwB`) — linha completa em P07 | ativo | Cotação com fornecedor fora do catálogo. | ver P07 | Gifts (preço/fornecedor) ou Supply (fornecedor fora do catálogo, DD-60) | RB-040 (cita N2-103) | `validacao/n8n/N8N-N2.md:42` |
| N2-168 · notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) — linha completa em P22 | inativo | Alerta de cotação/compra parada. | ver P22 | Supply + Zapp (DD-65) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regra R-16) | `validacao/n8n/N8N-N2.md:107` |

## P22

*Ordem de compra* — 3 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-131 · Enviar Mensagem Ordem de Compras Fornecedor (`TmqT0yI0Tn04_siQgkFQ_`) | ativo | Manda ao fornecedor pelo WhatsApp comercial o fechamento do pedido ("frete por nossa conta, iremos coletar") e, 3 s depois, pede para confirmar a chave PIX. | "Confirma" a chave PIX perguntando ao fornecedor pelo WhatsApp (contra REGRAS-PAGAMENTO A10). | Supply (OC pelo Zapp); chave validada no Singu; pagamento no Finance | RB-073 (cita N2-131); RB-015 (cita N2-131) | `validacao/n8n/N8N-N2.md:70` |
| N2-151 · Integração Bitrix24 com API de 2 Fornecedores (`WKC0KViNvm9RCwc2`) | ativo | Recebe do Bitrix a chamada de "novos pedidos a fornecedores" e não faz nada. | Só o gatilho, sem nenhum passo (ativo e vazio). | Supply (pedido às APIs XBZ/SPOT) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-215) | `validacao/n8n/N8N-N2.md:90` |
| N2-168 · notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) | inativo | Avisava no chat do Bitrix "Materiais aguardando compra há mais de 24 horas". | Lia a planilha de Ordens de Compra; aviso pelo Bitrix. | Supply + Zapp (DD-65) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regra R-16) | `validacao/n8n/N8N-N2.md:107` |
| N2-150 · Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) — linha completa em P14 | ativo | Ordens de compra alteradas na planilha vão ao banco dos painéis. | ver P14 | Champions (pedido) e Supply (OC) | RB-151 (cita N2-150); RB-141 | `validacao/n8n/N8N-N2.md:89` |

## P23

*Pagar fornecedor* — 7 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-1 · [1.1] CP - Verifica se tem todas informacoes (`AM9DfoP5IiZVWw3c`) | ativo | Sub-fluxo que confere se o pedido de pagamento PIX tem valor, chave PIX, favorecido e banco; devolve "liberado" ou o que falta; não grava nada. | Só o PIX é conferido (boleto passa sem checagem); não trava pagamento duplicado (o plano registra isso no RB-009). | Finance | RB-009 (cita N1-1) | `validacao/n8n/N8N-N1.md:26` |
| N1-3 · [1] Financeiro - recebe ordem (`VbWHMhZzVud5LfjH`) | ativo | Webhook chamado pelo card do Bitrix: paga PIX ou boleto ao fornecedor por outro n8n (Sicoob, Inter, Transfeera), anexa o comprovante, move o card para pago/falhou com o motivo; também emite boleto de cobrança. | Grava uma "marca" do pagamento no Redis mas nunca a consulta antes de pagar: sem trava contra pagar duas vezes (contradição C2); paga na chave digitada no card, sem comparar com a cadastrada (C1); webhook sem autenticação; senha de embaralhamento fixa nos nós «Code in JavaScript», «criptografa informacoes», «Code in JavaScript2». | Finance (P23 e boleto P40); aviso de "pago" pelo Supply via Zapp (DD-43) | RB-008 (cita N1-3); RB-009 a RB-016 (pagamento); boleto: RB-143 (função) | `validacao/n8n/N8N-N1.md:28` |
| N1-8 · [3] Financeiro - Gerador de comprovante (`v3VchtT92n1UZ2Kq`) | ativo | Monta o comprovante (Sicoob, Inter ou Transfeera; PIX ou boleto) em HTML, gera a imagem no Gotenberg e devolve ao n8n de pagamentos. | O comprovante é gerado pela Promo, não é o emitido pelo banco; webhook sem autenticação. | Finance | RB-011 (cita N1-8) | `validacao/n8n/N8N-N1.md:33` |
| N1-49 · Baixa Pagamento - Comprovante (`zMQv0mrlu7PfNazl`) | ativo | Recebe o comprovante do Painel Financeiro, salva no Google Drive e marca o pagamento como PAGO na tabela de pagamentos diários (Supabase da VPS). | Webhook aberto a qualquer site (CORS "*") e sem autenticação: qualquer um que saiba o endereço marca pagamento como pago (C3); chave do Supabase da VPS no nó «Supabase - Gravar PAGO». | Finance | RB-011 (cita N1-49) | `validacao/n8n/N8N-N1.md:74` |
| N2-125 · Enviar Comprovante de Pagamento Fornecedor (`x0WywTTzsjf7vxauu14Z1`) | ativo | Do card de pagamento (SPA 1136) manda ao fornecedor pelo WhatsApp comercial "PIX realizado", cada comprovante e o pedido para liberar a coleta. | Com vários comprovantes a frase de confirmação sai uma vez por comprovante; dois caminhos (N2-125 e N2-126) mandam o mesmo comprovante (contra REGRAS-PAGAMENTO B2/DD-43). | Supply envia uma vez pelo Zapp depois do "pago" do Finance | RB-013 (cita N2-125) | `validacao/n8n/N8N-N2.md:64` |
| N2-126 · Enviar Comprovante de Pagamento Ordem Compras (`aS2T2eb3Gl_GqKdUqQgAX`) | ativo | Cópia da N2-125 para o card de Ordem de Compras (SPA 2216). | Mesmo defeito da N2-125; segundo caminho para o mesmo comprovante. | Supply (DD-43) | RB-013 (cita N2-126) | `validacao/n8n/N8N-N2.md:65` |
| N2-169 · notificacao-pagamento-realizado (`ftBej5v9VhQDOrjp`) | inativo | Montava "Pagamento Solicitado" (fornecedor, valor integral / 50% entrada / 50% restante, chave PIX, favorecido) e mandava no chat do Bitrix. | Chave PIX e favorecido expostos num chat (contra A10 e DD-07). | Supply pede, Finance paga (DD-10, DD-43, RN-21) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-008) | `validacao/n8n/N8N-N2.md:108` |
| N2-131 · Enviar Mensagem Ordem de Compras Fornecedor (`TmqT0yI0Tn04_siQgkFQ_`) — linha completa em P22 | ativo | Pergunta ao fornecedor se a chave PIX continua a mesma antes de transferir. | ver P22 | Supply (OC pelo Zapp); chave validada no Singu; pagamento no Finance | RB-073 (cita N2-131); RB-015 (cita N2-131) | `validacao/n8n/N8N-N2.md:70` |

## P24

*Produção no fornecedor* — 1 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-37 · Atualizar Status Pedidos SPOT (`T7FXbu7BCmG227BS`) | ativo | A cada 30 min consulta na SPOT os pedidos abertos da SPA 2226, traduz o status (8 estados) e atualiza o card. | 48 autenticações/dia + 1 consulta por pedido, acima do teto de 22 chamadas/dia da SPOT (C10); chave de acesso da SPOT na URL do nó «Autenticar SPOT». | Supply | RB-075 (cita N1-37) | `validacao/n8n/N8N-N1.md:62` |
| N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) — linha completa em P32 | ativo | Foto da peça piloto do fornecedor vai ao grupo para aprovar. | ver P32 | Fast (registro de primeira peça, DD-39/DD-40); foto do fornecedor pelo Supply; aviso pelo Zapp | RB-114 (cita N1-23) | `validacao/n8n/N8N-N1.md:48` |

## P26

*Modal* — 7 fluxo(s) com linha completa, 5 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-17 · Agrupar Pedidos Lalamove - Bitrix24 (`q1RdAG1wkceqhPoO`) | ativo | Pedidos com o mesmo par coleta → entrega viram uma corrida: soma volumes, junta nº de pedido do fornecedor e OC e fecha o card original como "agrupado". | Nenhum defeito de lógica apontado; token Bitrix em 6 nós. | Lalamove V2 chamado pelo Loggi | RB-096 (cita N1-17) | `validacao/n8n/N8N-N1.md:42` |
| N1-80 · Buscar Transportadoras \| Planejamento LOG (`vSLYV7myz1IwBTrb`) | ativo | Igual ao N1-79, gravando na SPA 1452 (planejamento logístico). | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Loggi | RB-084 (cita N1-80) | `validacao/n8n/N8N-N1.md:105` |
| N2-95 · Cotação Automatica Planejamento LOG (`haS2HuCPZZY23ASK`) | inativo | Cópia da N2-94 para o funil Planejamento LOG (SPA 1452). | Cópia inativa com os mesmos segredos da N2-94. | Loggi (desligar) | RB-085 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N2.md:34` |
| N2-96 · Cotação Lalamove ==> Painel de Compras (`k2ffNANXUFW2ZeD5`) | ativo | Chamado pelo Painel de Compras: geocodifica, calcula distância, assina e cota na Lalamove e grava a cotação no Supabase da Atomica. | Chama o ambiente de TESTE (sandbox) da Lalamove; chave/segredo Lalamove, chave distancematrix e chave do Supabase da Atomica escritas nos nós; criado em 02/12. | Lalamove V2 via Loggi (DD-12) | RB-090 (cita N2-96) | `validacao/n8n/N8N-N2.md:35` |
| N2-97 · Cria Cotação LOG - Lalamove (`cwJP4r31a7wbkBBn`) | ativo | Mesmo cálculo da N2-96 na Lalamove de produção, gravando valor, cotação, paradas e taxas no card da SPA 1690. | Chave e segredo Lalamove no código; chave distancematrix em 3 nós. | Lalamove V2 via Loggi | RB-090 (cita N2-97) | `validacao/n8n/N8N-N2.md:36` |
| N2-132 · Enviar Mensagem Planejamento LOG (`63wG2IY2KdYAdJdZ`) | ativo | Cópia da N2-128 para o funil Planejamento LOG (SPA 1452). | Cópia ativa da N2-128 (aqui o caminho de erro está certo). | Loggi + Zapp | RB-084 (cita N2-132) | `validacao/n8n/N8N-N2.md:71` |
| N2-156 · 🚚 LLM-F01 — Cotação Lalamove (`okL0T8PgxeyFOnUn`) | inativo | Protótipo enxuto da N2-97 (veículo padrão moto). | Protótipo duplicado; segredo HMAC Lalamove no código e chave distancematrix na URL. | Lalamove V2 (desligar) | RB-090 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N2.md:95` |
| N1-42 · Automação Bitrix - busca transportadorasCopia (`rWMIeRqmTnhMOgXy`) — linha completa em P35 | inativo, arquivado | Mesma sugestão de transportadora pela rota. | ver P35 | Loggi | RB-084 (função; o cartão cita N1-79, 80) | `validacao/n8n/N8N-N1.md:67` |
| N1-79 · Buscar Transportadoras \| COTAÇÃO TRANSPORTE (`054ml58YIAUo2Yx1`) — linha completa em P35 | ativo | Mesma sugestão de transportadora para a coleta. | ver P35 | Loggi (cadastro no Singu, DD-03) | RB-084 (cita N1-79) | `validacao/n8n/N8N-N1.md:104` |
| N2-94 · Cotação Automatica LOG (`lLI5ZgwntfyjVy8w`) — linha completa em P35 | ativo | Mesma cotação para frete de entrada. | ver P35 | Loggi (plano-D14) | RB-085 (cita N2-94) | `validacao/n8n/N8N-N2.md:33` |
| N2-105 · Criar SPAs por Transportadoras (`l2S4SQQeATcRi9Be`) — linha completa em P35 | ativo | Cotação por transportadora também para coleta. | ver P35 | Loggi | RB-084 (cita N2-105) | `validacao/n8n/N8N-N2.md:44` |
| N2-128 · Enviar Mensagem Cotação LOG (`o5oUpgMhgc9QOoOzkzvIt`) — linha completa em P35 | ativo | Pedido de cotação de frete também para coleta. | ver P35 | Loggi + Zapp | RB-084 (cita N2-128) | `validacao/n8n/N8N-N2.md:67` |

## P27

*Coleta* — 5 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-38 · Atualiza status Lalamove (`Z9D3jFTLu1JFVGYd`) | inativo, arquivado | Recebia os eventos de status da corrida Lalamove, buscava o motorista e atualizava a SPA 1090. | Chave pública e secreta da Lalamove escritas nos 6 nós de status; substituído pelo N2-154. | Lalamove V2 | RB-090 (função; o cartão cita N2-154) | `validacao/n8n/N8N-N1.md:63` |
| N2-98 · Cria Order dentro do Lalamove LOG - Lalamove (`OQA0C5w3h1GhR20Q`) | ativo | Cria a corrida imediata na Lalamove (comprovante de entrega ligado), grava id e link no card e adiciona taxa de prioridade se vier. | Ramo de corrida agendada não ligado ao gatilho (nunca roda) e define a etapa duas vezes; taxa de prioridade sem teto nem aprovação (contra DD-13); chave/segredo Lalamove em 4 nós AUTH_*. | Lalamove V2 via Loggi | RB-090 (cita N2-98); RB-094 (teto) | `validacao/n8n/N8N-N2.md:37` |
| N2-100 · Criar Ordem no Lalamove (`1dfoAAhXzn0iYR8F`) | inativo | Versão da N2-98 para o Painel de Compras, gravando a corrida na tabela de coletas do Supabase da Atomica. | Em montagem (03–04/12), inativa; chave/segredo Lalamove e chave do Supabase da Atomica nos nós. | Lalamove V2 via Loggi | RB-090 (função; o plano não cita este fluxo) | `validacao/n8n/N8N-N2.md:39` |
| N2-118 · enc-motorista-lalamove (`mErg0l1gNizezGKq`) | ativo | Depois de criar a corrida, consulta a Lalamove até 20 vezes a cada 20 s esperando motorista e grava os dados dele e da coleta. | Espera por consulta repetida (~6,5 min) em vez do aviso da Lalamove; chave/segredo Lalamove e chave do Supabase da Atomica escritas no código. | Lalamove V2 | RB-090 (cita N2-118) | `validacao/n8n/N8N-N2.md:57` |
| N2-154 · Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) | ativo | Recebe da Lalamove a mudança de status da corrida, busca motorista ou comprovante de entrega e muda etapa/campo do card (SPA 1690). | Cancelado, rejeitado e expirado caem na mesma etapa; chave/segredo Lalamove em 7 nós de código. | Lalamove V2 → Loggi e Champions | RB-090 (cita N2-154) | `validacao/n8n/N8N-N2.md:93` |
| N1-17 · Agrupar Pedidos Lalamove - Bitrix24 (`q1RdAG1wkceqhPoO`) — linha completa em P26 | ativo | Junta coletas do mesmo par coleta → entrega numa só corrida. | ver P26 | Lalamove V2 chamado pelo Loggi | RB-096 (cita N1-17) | `validacao/n8n/N8N-N1.md:42` |

## P31

*Agendar gravação* — 2 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-50 · Bitrix24 - Agendamento Mudança de Etapa (SILK TÊXTIL) (`LqL5DxG7UCW3OK-CwMIt6`) | inativo, arquivado | Esperava até a data/hora agendada e mudava a etapa do card de silk têxtil (SPA 1296): a gravação entrava na fila na hora marcada. | Nenhum defeito apontado (arquivado); token Bitrix no nó. | Fast (agenda da gravação) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-120, regra R-25) | `validacao/n8n/N8N-N1.md:75` |
| N2-106 · Cronograma Manuseio (`T47r3GqOByd8Q9FI`) | inativo | Lembrete seg–sex 16h no grupo do Bitrix: das 16h às 17h30 programar no app externo o que gravar/manusear amanhã; fora da janela não é feito. | Depende de app externo; token Bitrix e CLIENT_ID do bot no nó. | Fast (+ aviso pelo Zapp) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-119/RB-120) | `validacao/n8n/N8N-N2.md:45` |

## P32

*Gravação* — 1 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) | ativo | Pega as fotos da peça piloto do card e manda, pelo bot, ao grupo do Bitrix para aprovação. | A aprovação acontece no chat, sem registro de quem aprovou nem quando; token Bitrix e CLIENT_ID do bot nos nós. | Fast (registro de primeira peça, DD-39/DD-40); foto do fornecedor pelo Supply; aviso pelo Zapp | RB-114 (cita N1-23) | `validacao/n8n/N8N-N1.md:48` |

## P32b

*Gravação externa* — 4 fluxo(s) com linha completa, 2 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-76 · Buscar Fornecedores Compras Gravação (`ERfhZM2TwUTqSMus`) | ativo | Converte a técnica (24 técnicas fixas no código) e grava na SPA 2212 as gravadoras marcadas com ela; anexa as fotos do SKU. | Quando não acha gravadora, o nó «Limpa Campo SPA» apaga o campo na SPA 2018 (cotação), não na 2212. | Supply lendo Singu (técnicas da empresa) e Gifts (técnicas e fotos) | RB-072 (cita N1-76) | `validacao/n8n/N8N-N1.md:101` |
| N1-77 · Buscar Fornecedores COT Gravação (`MqfcMjdHhMfkabOE`) | ativo | Igual ao N1-76, gravando na SPA 2018 (cotação de gravação). | Nenhum defeito próprio apontado; token Bitrix em 6 nós. | Supply | RB-072 (o plano liga N1-77 a RB-040/072/073, §9) | `validacao/n8n/N8N-N1.md:102` |
| N2-102 · Criar SPA COT COMPRAS GRAVAÇÃO (`jeVyfAyBtBECWEp5`) | ativo | Cópia da N2-101 para Compras (SPA 2212): uma cotação por gravadora marcada. | Cópia ativa da N2-101; token Bitrix em 4 nós. | Supply | RB-072 (o plano liga N2-101–104 a RB-040/072/073, §9) | `validacao/n8n/N8N-N2.md:41` |
| N2-130 · Enviar Mensagem COT Fornecedor Gravação (`p6a0wdS8vA78KvBb8lLEB`) | ativo | Cópia da N2-129 para gravadora: pede o preço da personalização com técnica, local, nº de cores e tamanho. | Cópia ativa da N2-129. | Supply + Zapp; ficha técnica do Gifts (DD-37) | RB-073 (cita N2-130) | `validacao/n8n/N8N-N2.md:69` |
| N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) — linha completa em P32 | ativo | Mesma aprovação para gravação externa. | ver P32 | Fast (registro de primeira peça, DD-39/DD-40); foto do fornecedor pelo Supply; aviso pelo Zapp | RB-114 (cita N1-23) | `validacao/n8n/N8N-N1.md:48` |
| N2-101 · Criar SPA COT COMERCIAL GRAVAÇÃO (`zyJspvR9Spjt77Wx`) — linha completa em P07 | ativo | Cotação com gravadora externa. | ver P07 | Supply (cotação de gravação) + Gifts (preço de gravação) | RB-040 (cita N2-101) | `validacao/n8n/N8N-N2.md:40` |

## P33

*Manuseio* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-106 · Cronograma Manuseio (`T47r3GqOByd8Q9FI`) — linha completa em P31 | inativo | Programação do manuseio do dia seguinte. | ver P31 | Fast (+ aviso pelo Zapp) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-119/RB-120) | `validacao/n8n/N8N-N2.md:45` |

## P34

*Romaneio* — 2 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-16 · Agrupar Pedidos Expedição Saida (`pT2gShSexJ5D4Vkl`) | ativo | Mantém um card de expedição de saída (SPA 1506) por negócio; se já existe, soma quantidades e volumes do card novo. | A soma não tem trava contra o mesmo produto chegar duas vezes. | Estoki | RB-125 (cita N1-16) | `validacao/n8n/N8N-N1.md:41` |
| N2-141 · Gerador de Etiquetas PDF - Corrigido (`i4415XhbD1yFXZpb`) | inativo | Gera etiqueta de volume 10×15 cm com código de barras da NF (HTML → PDF). | No mesmo fluxo há modelos soltos de comprovante de PIX/boleto com a aparência do Inter, Sicoob e Transfeera (contra REGRAS-PAGAMENTO B3). | Estoki ou Loggi | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-125, impressão de NF e etiquetas) | `validacao/n8n/N8N-N2.md:80` |
| N2-114 · 📄 Emissão NF Simples Remessa → Bitrix24 (`qzY4GNzfVbex68bq`) — linha completa em P36 | ativo | O pedido de NF nasce quando a remessa fica "aguardando emissão" na logística. | ver P36 | Finance emite (aviso pelo Zapp); pedido nasce no Estoki/Loggi | RB-133 (cita N2-114) | `validacao/n8n/N8N-N2.md:53` |

## P35

*Frete de saída* — 5 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-42 · Automação Bitrix - busca transportadorasCopia (`rWMIeRqmTnhMOgXy`) | inativo, arquivado | Sugeria transportadoras pela rota cidade de origem → destino e gravava a lista na SPA 1218. | Cópia arquivada do motor dos N1-79/80. | Loggi | RB-084 (função; o cartão cita N1-79, 80) | `validacao/n8n/N8N-N1.md:67` |
| N1-79 · Buscar Transportadoras \| COTAÇÃO TRANSPORTE (`054ml58YIAUo2Yx1`) | ativo | Normaliza cidades de origem e destino, procura as transportadoras que fazem a rota e soma à lista do card de cotação de transporte (SPA 1218). | Nenhum defeito de lógica apontado; token Bitrix em 3 nós. | Loggi (cadastro no Singu, DD-03) | RB-084 (cita N1-79) | `validacao/n8n/N8N-N1.md:104` |
| N2-94 · Cotação Automatica LOG (`lLI5ZgwntfyjVy8w`) | ativo | Do card de cotação de transporte (SPA 1218) cota em Rodonaves, Jamef, Braspress, FedEx/TNT, Total Express ou Melhor Envio e grava valor, nº e prazo; cada opção do Melhor Envio vira um card. | Jamef chamado no ambiente de homologação (`api-qa`); usuário/senha Rodonaves e Jamef e tokens Braspress, Total Express e Melhor Envio escritos em nós *_variables. | Loggi (plano-D14) | RB-085 (cita N2-94) | `validacao/n8n/N8N-N2.md:33` |
| N2-105 · Criar SPAs por Transportadoras (`l2S4SQQeATcRi9Be`) | ativo | Cria uma cotação por transportadora marcada no card de cotação de transporte (SPA 1218). | Se o card tem anexo, o fluxo baixa o arquivo e para (o nó de download não segue). | Loggi | RB-084 (cita N2-105) | `validacao/n8n/N8N-N2.md:44` |
| N2-128 · Enviar Mensagem Cotação LOG (`o5oUpgMhgc9QOoOzkzvIt`) | ativo | Pede cotação de frete à transportadora pelo WhatsApp comercial com CNPJs, cidades, peso, caixas, volumes e valor da NF. | O caminho de erro procura um nó que não existe e grava o comentário no cartão 0. | Loggi + Zapp | RB-084 (cita N2-128) | `validacao/n8n/N8N-N2.md:67` |

## P36

*Documento fiscal* — 6 fluxo(s) com linha completa, 3 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-60 · Bling OAuth — Reautorizar Conta (`99NltupQAXv8ni5o`) | ativo | Retorno do login do Bling: identifica qual das 3 contas voltou, troca o código por tokens e grava no Supabase da VPS. | client_id e client_secret das 3 contas Bling escritos no nó «Identifica Conta». | Finance (`bling-proxy`) | RB-018 (função: Bling por empresa emissora; o plano não cita este fluxo) | `validacao/n8n/N8N-N1.md:85` |
| N2-114 · 📄 Emissão NF Simples Remessa → Bitrix24 (`qzY4GNzfVbex68bq`) | ativo | Gatilho do banco de logística: monta o pedido de NF de simples remessa (itens, volumes, peso, valor) e manda pelo bot do Bitrix ao Financeiro. Roda de verdade (05/12). | Um único destinatário fixo do Financeiro no código; chave do Supabase da Atomica e CLIENT_ID do bot nos nós; editado em 04/12. | Finance emite (aviso pelo Zapp); pedido nasce no Estoki/Loggi | RB-133 (cita N2-114) | `validacao/n8n/N8N-N2.md:53` |
| N2-160 · NFe Bling (`TVBNj3IFZPMa8aEj`) | ativo | Do card de faturamento (SPAs 1470/1474) valida, monta a NF-e (cliente, natureza, NCM, frete, volumes) e cria no Bling. | O nó «Cria NFe Rascunho» não está ligado ao «Emitir»: a nota fica em rascunho e DANFE, etiqueta e atualização do card não acontecem; tokens e client_secret do Bling numa tabela de um Postgres de teste. | Finance | RB-130 (cita N2-160) | `validacao/n8n/N8N-N2.md:99` |
| N2-161 · Nfe Bling - Endereço Diferente (`BOvTngw6bu8QKwyG`) | ativo | Cópia da N2-160 para entrega em endereço diferente (destinatário vindo da chamada); aqui emite, baixa DANFE, gera etiqueta e atualiza o card. | Nenhum defeito próprio apontado; tokens do Bling na mesma tabela de teste. | Finance (endereço do Singu) | RB-130 (cita N2-161) | `validacao/n8n/N8N-N2.md:100` |
| N2-162 · NFe Financeiro - Reemissão (`HbmikHJB2p32AX9E`) | ativo | Chamado pelo Painel Financeiro: limpa número, chave, PDF, XML e erro da NF, volta a PROCESSANDO e chama o fluxo principal (N2-164). Roda de verdade (05/12). | Chama o N2-164 sem autenticação; apaga os dados da NF anterior (o alvo pede reemissão com motivo, sem apagar). | Finance | RB-131 (cita N2-162) | `validacao/n8n/N8N-N2.md:101` |
| N2-164 · Nota Fiscal \| Painel Financeiro (`kfNhnBZZ50ITnlqk`) | ativo | Do Painel Financeiro: confere NCM de 8 dígitos em todos os itens, valida o CNPJ na CNPJá, cria e emite a NF-e no Bling, baixa DANFE, gera etiqueta e grava a NF. | Alterado e testado à mão em 05/12 (DD-24); chave do Supabase da Atomica e chave da CNPJá escritas nos nós; webhook sem autenticação. | Finance (o Painel Financeiro sai, plano-D30) | RB-130 (cita N2-164) | `validacao/n8n/N8N-N2.md:103` |
| N1-74 · Buscar Empresa Endereço Entrega Diferente (`lLzyYXFO73fcRcS4`) — linha completa em P15 | ativo | Dados do recebedor vão para a nota de transporte e o faturamento. | ver P15 | Champions lendo o Singu; NF pelo Finance | RB-045 (cita N1-74) | `validacao/n8n/N8N-N1.md:99` |
| N1-78 · Buscar NF Bling para Cotações (Brasil Marcas) - a cada 30min (`tk0rw7hljTkbBb8B`) — linha completa em P38 | inativo | Casa a NF emitida com a cotação de frete. | ver P38 | Finance (NF) avisa o Loggi (`nf.autorizada`) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-130 `nf.autorizada`; RB-134) | `validacao/n8n/N8N-N1.md:103` |
| N2-165 · notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) — linha completa em P40 | inativo | Alerta de NF ainda não emitida. | ver P40 | Finance gera, Zapp entrega | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-132 "urgente após 3 dias"; RB-144) | `validacao/n8n/N8N-N2.md:104` |

## P37

*Despacho* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-141 · Gerador de Etiquetas PDF - Corrigido (`i4415XhbD1yFXZpb`) — linha completa em P34 | inativo | Etiqueta do volume para o despacho. | ver P34 | Estoki ou Loggi | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-125, impressão de NF e etiquetas) | `validacao/n8n/N8N-N2.md:80` |

## P38

*Rastreio* — 4 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-10 · Acompanhar-Entrega-Rodonaves (`aYwJSYeSQ9a9ZQgi`) | ativo | Chamado pela SPA 1230: consulta o rastreio Rodonaves por protocolo ou NF; muda a etapa (Na transportadora / Em trânsito / Risco / Atrasado), grava previsão e último evento e comenta. | Usuário e senha da Rodonaves escritos no nó «🔑 Token Rodonaves»; webhook sem autenticação. | Loggi (+ status no Champions, aviso pelo Zapp) | RB-135 (cita N1-10); RB-136 (faixas Risco/Atrasado) | `validacao/n8n/N8N-N1.md:35` |
| N1-20 · 🚨 Alertas - Entregas Paradas → Bitrix24 (`styVofru022z2trw`) | ativo | Seg–sex lê a visão de entregas paradas no Supabase da VPS e manda a lista pelo bot de logística do Bitrix. | O nome diz "8h e 13h", mas só existe o horário das 8h; chave do Supabase da VPS escrita nos cabeçalhos. | Loggi (alerta) entregue pelo Zapp (DD-42) | RB-136 (cita N1-20) | `validacao/n8n/N8N-N1.md:45` |
| N1-40 · Atualiza Tracking Painel (`jyavCTGYmtdfmKmf`) | ativo | Rastreia Rodonaves, Braspress, SSW, Total Express e Sol Cargas pela cotação de frete; calcula status, previsão e risco de atraso e grava no Supabase da VPS (239 execuções em 2 h). | Chave "service_role" (acesso total ao banco) escrita no nó «Parse»; senha da Rodonaves e tokens Total Express/Braspress/Sol Cargas nos nós; transportadora decidida por texto livre; Jamef, FedEx/TNT e Melhor Envio sem rastreio; webhook sem autenticação. | Loggi (status ao Champions por `entrega.status`) | RB-135 (cita N1-40) | `validacao/n8n/N8N-N1.md:65` |
| N1-78 · Buscar NF Bling para Cotações (Brasil Marcas) - a cada 30min (`tk0rw7hljTkbBb8B`) | inativo | Para cotações de frete sem NF, acha no Bling a NF mais recente do mesmo CNPJ destinatário, grava na cotação e dispara o rastreio (N1-40). | Nenhum defeito apontado (token do Bling lido do banco); desligado; editado em 24/11 (C5). | Finance (NF) avisa o Loggi (`nf.autorizada`) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-130 `nf.autorizada`; RB-134) | `validacao/n8n/N8N-N1.md:103` |

## P39

*Entrega* — 3 fluxo(s) com linha completa, 4 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-123 · ✅ Entrega Confirmada → Bitrix24 (`uv2Sd90sJdhZAMed`) | ativo | Gatilho do banco quando a entrega é confirmada: avisa gestores e vendedor (pedido, transportadora, NF, no prazo/antes/atraso, quem recebeu, itens e presentes). Roda de verdade (06/12). | Atraso contado em dias corridos (a régua é em dias úteis); gestores e vendedores fixos no código; chave do Supabase da Atomica no nó. | Loggi (`pedido.entregue`) → Champions → Zapp | RB-137 (cita N2-123) | `validacao/n8n/N8N-N2.md:62` |
| N2-127 · Enviar Dados de Entrega - Pos Vendas (`EO6uwgeONdOJZ5zf`) | ativo | Manda ao grupo de pós-venda do Bitrix cliente, negócio, produtos entregues e fotos do comprovante de entrega (SPA 1230). | Se o card não tem foto, nada é enviado. | Loggi → Champions (pós-venda) → Zapp | RB-137 (cita N2-127); RB-140 | `validacao/n8n/N8N-N2.md:66` |
| N2-166 · notificação-entregas-semanais (`JGqBzpWVUTlBP3Eb`) | inativo | Filtrava as entregas da semana (segunda a sábado) e mandava a lista no chat do Bitrix. | Pede para conferir a planilha de controle de vendas (planilha como fonte); aviso pelo Bitrix. | Loggi + Zapp (DD-42) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-144) | `validacao/n8n/N8N-N2.md:105` |
| N1-10 · Acompanhar-Entrega-Rodonaves (`aYwJSYeSQ9a9ZQgi`) — linha completa em P38 | ativo | Entregue → baixa o comprovante de entrega e anexa no card. | ver P38 | Loggi (+ status no Champions, aviso pelo Zapp) | RB-135 (cita N1-10); RB-136 (faixas Risco/Atrasado) | `validacao/n8n/N8N-N1.md:35` |
| N1-20 · 🚨 Alertas - Entregas Paradas → Bitrix24 (`styVofru022z2trw`) — linha completa em P38 | ativo | Alerta de entrega parada ao time. | ver P38 | Loggi (alerta) entregue pelo Zapp (DD-42) | RB-136 (cita N1-20) | `validacao/n8n/N8N-N1.md:45` |
| N1-40 · Atualiza Tracking Painel (`jyavCTGYmtdfmKmf`) — linha completa em P38 | ativo | Marca entregue/atrasado e grava os eventos da entrega. | ver P38 | Loggi (status ao Champions por `entrega.status`) | RB-135 (cita N1-40) | `validacao/n8n/N8N-N1.md:65` |
| N2-154 · Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) — linha completa em P27 | ativo | Status "entregue" busca o comprovante de entrega (POD). | ver P27 | Lalamove V2 → Loggi e Champions | RB-090 (cita N2-154) | `validacao/n8n/N8N-N2.md:93` |

## P40

*Cobrança / NF de venda / boleto* — 4 fluxo(s) com linha completa, 2 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-92 · Conciliação Bancária (`GnoTk77W9XAU6qW0`) | ativo | Recebe o extrato (Sicoob ou Asaas) de uma tela e casa cada linha com a parcela (EXATO, APROXIMADO, SEM_MATCH), com juros 2% + 0,1%/dia; não grava nada. | Tolerância de R$ 1,00 diverge da do Finance (R$ 0,50) — decisão do dono pendente; webhook sem autenticação (CORS "*"). | Finance | RB-143 (cita N2-92) | `validacao/n8n/N8N-N2.md:31` |
| N2-143 · Google Drive para Boletos Bitrix24 v2 (`MfaX5Lfgl22cKY7M`) | inativo | Baixava boletos de pastas do Google Drive, subia no Drive do Bitrix e anexava num card de boletos (SPA 1238). | Anexa sempre no mesmo card fixo do código. | Finance (DD-68) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-143) | `validacao/n8n/N8N-N2.md:82` |
| N2-165 · notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) | inativo | Recebia a lista de pedidos e avisava no chat do Bitrix "Emissão de NF pendente há 3 dias ou mais". | Dependia de planilha/robô externo; aviso pelo Bitrix (contra DD-42). | Finance gera, Zapp entrega | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-132 "urgente após 3 dias"; RB-144) | `validacao/n8n/N8N-N2.md:104` |
| N2-170 · notificação-parcelas-vencidas (`eG37xUlEzKsmemnN`) | inativo | Deveria avisar no chat as parcelas vencidas há mais de 1 dia. | Os nós não estão ligados entre si: o fluxo não faz nada. | Finance (régua de cobrança, DD-42) + Zapp | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-142) | `validacao/n8n/N8N-N2.md:109` |
| N1-3 · [1] Financeiro - recebe ordem (`VbWHMhZzVud5LfjH`) — linha completa em P23 | ativo | Caminho (c): emite boleto de cobrança, salva o PDF e cria card na SPA 1238 ("boleto em triagem"). | ver P23 | Finance (P23 e boleto P40); aviso de "pago" pelo Supply via Zapp (DD-43) | RB-008 (cita N1-3); RB-009 a RB-016 (pagamento); boleto: RB-143 (função) | `validacao/n8n/N8N-N1.md:28` |
| N1-49 · Baixa Pagamento - Comprovante (`zMQv0mrlu7PfNazl`) — linha completa em P23 | ativo | Baixa do título com comprovante (evento `pagamento.efetuado`). | ver P23 | Finance | RB-011 (cita N1-49) | `validacao/n8n/N8N-N1.md:74` |

## P41

*Pagamento de frete* — 0 fluxo(s) com linha completa, 1 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-92 · Conciliação Bancária (`GnoTk77W9XAU6qW0`) — linha completa em P40 | ativo | O relatório marca também P41; o vínculo com pagamento de frete NÃO VERIFICADO. | ver P40 | Finance | RB-143 (cita N2-92) | `validacao/n8n/N8N-N2.md:31` |

## P42

*Pós-venda* — 0 fluxo(s) com linha completa, 2 com linha completa em outro passo.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-123 · ✅ Entrega Confirmada → Bitrix24 (`uv2Sd90sJdhZAMed`) — linha completa em P39 | ativo | Gestores e vendedor recebem a confirmação com itens e presentes incluídos. | ver P39 | Loggi (`pedido.entregue`) → Champions → Zapp | RB-137 (cita N2-123) | `validacao/n8n/N8N-N2.md:62` |
| N2-127 · Enviar Dados de Entrega - Pos Vendas (`EO6uwgeONdOJZ5zf`) — linha completa em P39 | ativo | Pós-venda recebe a prova de entrega com a lista de itens. | ver P39 | Loggi → Champions (pós-venda) → Zapp | RB-137 (cita N2-127); RB-140 | `validacao/n8n/N8N-N2.md:66` |

## P45

*Recompra / carteira* — 3 fluxo(s) com linha completa.

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-33 · Atualização Histórico Carteira Comercial (`Ox7AHtvldzDR9qbG`) | inativo, arquivado | Gravava na empresa a data da última edição no Bitrix (base da carteira/rodízio). | Mesmo caminho de webhook do N1-81 (duplicado, `validacao/n8n/N8N-N1.md:253`); código do webhook Bitrix escrito no nó «Variávies-Api-Token». | Singu | RB-214 (função; o cartão cita N1-81) | `validacao/n8n/N8N-N1.md:58` |
| N1-81 · Buscar última Atualização (`jWQt71CghmHdgP8t`) | ativo | Grava na empresa a data da última alteração no Bitrix ("última atualização", base da carteira parada/rodízio). | "Última atualização" = última edição no Bitrix, não a última interação real; código do webhook Bitrix escrito no nó «Variávies-Api-Token»; mesmo caminho do N1-33. | Singu | RB-214 (cita N1-81) | `validacao/n8n/N8N-N1.md:106` |
| N2-159 · Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) | inativo | Avisa os vendedores do rodízio anual: mandar a lista de clientes ativos até 30/09; os inativos são redistribuídos. | Rodízio por lista anual contra DD-41/DD-52; destinatários no código só com um teste; data fixa já passou. | Singu (carteira e rodízio) | RB-214 (função; o cartão cita o rodízio do N3) | `validacao/n8n/N8N-N2.md:98` |

## Fluxos fora da jornada

Não executam passo do pedido (teste, catálogo, infraestrutura, ferramenta, premiação, RH/DP, assistente de consulta). Listados para que nada se perca.

- N1-13 · Adicionar Novo Fornecedor Bitrix24 (`Y4K7cmj8WpYwrbU4`) · inativo · teste (cria fornecedor de teste) — `validacao/n8n/N8N-N1.md:38`
- N1-14 · Adicionar Novo Fornecedor Bitrix24 (`sFP0Yn6DfeW2EeeW`) · inativo, arquivado · teste duplicado do N1-13 — `validacao/n8n/N8N-N1.md:39`
- N1-15 · Adicionar novo item - SPA \| LALAMOVE LOG (`DlWfw2mHJ7jNDYdl`) · inativo, arquivado · teste (item fixo da SPA Lalamove) — `validacao/n8n/N8N-N1.md:40`
- N1-18 · AI-ENRICH-PRODUCTS-DEEPSEEK (`yxLVtJ9PLbfAzoqA`) · inativo · catálogo: textos de produto por IA gravados no Gifts — `validacao/n8n/N8N-N1.md:43`
- N1-19 · AI-ENRICH-PRODUCTS-DEEPSEEK-V2 (`rSUmKdWlPU8BOLdI`) · inativo · catálogo: versão 2 do N1-18 (texto não cita o fornecedor) — `validacao/n8n/N8N-N1.md:44`
- N1-21 · 🗑️ Apagar TODOS os Produtos - Bitrix24 (`zGeN8hVJNkPmCvcfXunuk`) · inativo · ferramenta destrutiva (apaga o catálogo do Bitrix) — `validacao/n8n/N8N-N1.md:46`
- N1-24 · Armazena id de arquivos da pasta (`OD4LE8B3ED9HBBzZ`) · inativo · arquivos do Google Drive compartilhados por link — `validacao/n8n/N8N-N1.md:49`
- N1-27 · ASIA - ATUALIZAÇÃO ESTOQUE + PREÇO (`5e5de815-0eed-49af-b3e4-b26e5a5268db`) · inativo · catálogo Asia → Gifts (estoque e preço) — `validacao/n8n/N8N-N1.md:52`
- N1-28 · ASIA - GESTÃO DE PRODUTOS (`mG0X1FPmDMBXfrQK`) · inativo · catálogo Asia → Gifts (carga completa) — `validacao/n8n/N8N-N1.md:53`
- N1-29 · ASIA - IMPORTAR IMAGENS + VÍDEOS (`8bI0GdtoKJMFIPsh`) · ativo · catálogo Asia → Gifts (imagens); chama servidor MCP sem credencial; fica no n8n (plano §8) — `validacao/n8n/N8N-N1.md:54`
- N1-30 · ativa workflow pra buscador de conversas (`H6VYhi77j18JGNOA`) · inativo, arquivado · morto (liga outro fluxo) — `validacao/n8n/N8N-N1.md:55`
- N1-31 · Atualiza Bitrix - XBZ - Atualiza estoque e preço (`X1vDU4kUbREb1iuf`) · inativo · catálogo antigo → Bitrix — `validacao/n8n/N8N-N1.md:56`
- N1-32 · Atualização Dados Item - SPA \| LALAMOVE LOG (`0uonVD1GxhOljtpI`) · inativo, arquivado · teste — `validacao/n8n/N8N-N1.md:57`
- N1-35 · Atualizar Dados Fornecedor Bitrix24 (`S4nGkUgm2RmaYHSg`) · inativo · teste — `validacao/n8n/N8N-N1.md:60`
- N1-39 · Atualiza tabela de IDs - Bitrix <=> Fornecedores (`xL3Yw53TIIptMJfO`) · inativo · catálogo antigo (pares de id) — `validacao/n8n/N8N-N1.md:64`
- N1-41 · Auditoria Financeiro Planilhas vs Banco (`sSgAkj82Zi5wJMOz`) · inativo, arquivado · conferência planilha × banco de vendas (qualidade de dado, ligada a P40); sem cartão — NÃO VERIFICADO — `validacao/n8n/N8N-N1.md:66`
- N1-48 · Backup - Workflows (`5Yms4QxVqUPpLrk6`) · ativo · infra: cópia semanal dos fluxos (com as senhas escritas neles) no Google Drive; fica no n8n — `validacao/n8n/N8N-N1.md:73`
- N1-51 · Bitrix24 - Envio WhatsApp via EvolutionAPI (`MFVqHBUakZLVIUpQ`) · inativo, arquivado · portal Bitrix de outra empresa (<mascarado>) — `validacao/n8n/N8N-N1.md:76`
- N1-52 · Bitrix24 - Excluir Fornecedores (`yQmA6i7qcfEdeu9g`) · inativo · ferramenta de limpeza (apaga empresas de uma carga errada) — `validacao/n8n/N8N-N1.md:77`
- N1-53 · Bitrix - Asia - Atualiza estoque e preço (`pwPeCScrNlCYkXIw`) · inativo · catálogo antigo → Bitrix — `validacao/n8n/N8N-N1.md:78`
- N1-54 · Bitrix - Atualiza estoque e preço (`JnYp0hdEwXkkKCD5`) · inativo · catálogo antigo → Bitrix — `validacao/n8n/N8N-N1.md:79`
- N1-55 · Bitrix - Atualizar cor no campo de seleção (`2tAq1PZAzNMbOAa5`) · inativo · catálogo antigo (cores) — `validacao/n8n/N8N-N1.md:80`
- N1-56 · Bitrix - Cadastra Novos Items (`ScwDNrC7pc0JsXBw`) · inativo · catálogo antigo (cadastro de produto) — `validacao/n8n/N8N-N1.md:81`
- N1-58 · Bitrix - Inserir cores no campo de seleção (`W7EqpQm5YSRYA2Sa`) · inativo · catálogo antigo (cores) — `validacao/n8n/N8N-N1.md:83`
- N1-59 · Bitrix - SOMARCAS - Atualiza estoque e preço (`bGjpLk9kxjkiRNtp`) · inativo · catálogo antigo → Bitrix — `validacao/n8n/N8N-N1.md:84`
- N1-61 · Bolao da Semana (`bsR7Qy3BDnEfMaAd`) · inativo · premiação comercial (DD-55; pago junto da comissão, ligado a P44); sem cartão — `validacao/n8n/N8N-N1.md:86`
- N1-62 · Bolao Diario (`AF2NqUjlTkry0Gab`) · inativo · premiação comercial (DD-55); sem cartão — `validacao/n8n/N8N-N1.md:87`
- N1-63 · BOLÃO DIÁRIO - Bitrix24 Enquete (`aS1ktyFcEeyjuX1B`) · inativo, arquivado · premiação comercial (DD-55) — `validacao/n8n/N8N-N1.md:88`
- N1-64 · Bolao Diario SerieB (`b2i9P1aQnqgg40Ic`) · inativo · premiação comercial (DD-55); sem cartão — `validacao/n8n/N8N-N1.md:89`
- N1-65 · ⚡ Bootstrap Alert — wpp2 Recreate Detector (`UvZftuvR8nr5zjDI`) · ativo · infra WhatsApp (chama função do banco sem chave); fica no n8n — `validacao/n8n/N8N-N1.md:90`
- N1-66 · Bot Financeiro - Lia (`YUtadE7XrbEFIYF9`) · ativo · assistente de consulta do Financeiro (vendas, parcelas, NF pendente) — RB-192 — `validacao/n8n/N8N-N1.md:91`
- N1-67 · Bot Vales Colaboradores (`FEhSRaUtRJtqIK7Z`) · inativo, arquivado · vale de colaborador (DP V3) — `validacao/n8n/N8N-N1.md:92`
- N1-71 · Busca Dados Fornecedor Bitrix24 (`QIvPfVjCys3mDHDr`) · inativo · teste — `validacao/n8n/N8N-N1.md:96`
- N1-72 · Buscar Campos no Bitrix24 (`wq5OfAHtPSefZncx`) · inativo · ferramenta de desenvolvedor — `validacao/n8n/N8N-N1.md:97`
- N1-73 · Buscar dados item - SPA\| LALAMOVE LOG (`4wuagljlBfReWe1T`) · inativo, arquivado · teste — `validacao/n8n/N8N-N1.md:98`
- N1-75 · Buscar Endereço Bitrix24 (`JoSKIpKNFDt2uGwc`) · inativo, arquivado · transferência entre filiais com a DANFE (Estoki + Finance); sem cartão — NÃO VERIFICADO — `validacao/n8n/N8N-N1.md:100`
- N1-83 · CALC - Ano Consolidado (`mdlSuk4j2v66JQ1u`) · ativo · relatório anual de vendas para a assistente Lia — o plano liga a RB-141 — `validacao/n8n/N8N-N1.md:108`
- N1-84 · calcular_parcelas_receberbd (`L5J1K3wh4f0OgfPD`) · ativo · consulta de parcelas a receber para a Lia (ligada a P40) — RB-141 — `validacao/n8n/N8N-N1.md:109`
- N1-85 · CALC - Vendas Mensais (`C4cDOJa4GfUFw0oz`) · ativo · consulta de vendas do mês para a Lia com a regra "NF de venda só depois da entrega" (ligada a P40) — RB-132 — `validacao/n8n/N8N-N1.md:110`
- N2-86 · cerebro-pendencias-bitrix (`cerebro-pend-bx01`) · ativo · ferramenta pessoal do dono (tarefas do Cérebro no Bitrix); erro nas 2 execuções visíveis — `validacao/n8n/N8N-N2.md:25`
- N2-87 · cerebro-revisao-semanal (`mO5G9fHuMV13l5M9`) · ativo · ferramenta pessoal/TI (relatório semanal) — `validacao/n8n/N8N-N2.md:26`
- N2-88 · ChatBot Joaquim com IA e Bitrix24 (`MzNGsMuqC1iazuhH`) · ativo · assistente comercial de consulta (orçamentos, contagem de empresas) + porta de portal de outra empresa — RB-192 — `validacao/n8n/N8N-N2.md:27`
- N2-93 · Cooperativas — Relatório Hierárquico (Singu) (`y19jhkYrxnRmjLgK`) · inativo · relatório PDF de cooperativas (contra DD-07) — `validacao/n8n/N8N-N2.md:32`
- N2-107 · debug-lalamove-get-order (`26ucuCR3U4wc5rJ8`) · inativo · teste/depuração — `validacao/n8n/N8N-N2.md:46`
- N2-108 · Deleta produtos (`nMY4idTy2bUvMhVr`) · inativo · ferramenta destrutiva (apaga produtos do Bitrix) — `validacao/n8n/N8N-N2.md:47`
- N2-109 · 🛡️ Deploy Guardian — we-dream-big (Produção) (`QLlbCuGecYkYzOhI`) · inativo · monitoria de TI (deploys) — `validacao/n8n/N8N-N2.md:48`
- N2-111 · Descobrir NCM via Gemini (`5TJn0I3iEmTITjWV`) · ativo · catálogo: NCM do produto por IA (pré-requisito da NF, P36) — RB-039 — `validacao/n8n/N8N-N2.md:50`
- N2-115 · Encerrar Bolão Diario (`fAVtR9YO6Z5wwRrS`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:54`
- N2-116 · Encerrar Bolão Semanal (`ouuSavJb3EsHksMB`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:55`
- N2-117 · Encerrar Bolão SerieB (`9HIxv9eyqnSrja6T`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:56`
- N2-119 · Enquete Diaria (`hrRVaHIzz4dwABqQ`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:58`
- N2-120 · Enquete Diaria SerieB (`lr8hC6cOBArOULXW`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:59`
- N2-121 · Enquete Semanal (`RDRHi30bYq9oYg9E`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:60`
- N2-133 · Evolution DB - Cleanup Diário Automático (`XtYglvu8YPmJ5Dho`) · inativo · manutenção de TI (banco da Evolution) — `validacao/n8n/N8N-N2.md:72`
- N2-136 · 🏁 Fechamento da Semana - Bolão de Vendas (`Fw62XeGQVdnEE5Sp`) · inativo · premiação comercial (DD-55) — `validacao/n8n/N8N-N2.md:75`
- N2-140 · Fluxo RH - Escavador (`Cqi3FYJjBOSLTnA5`) · ativo · recrutamento (processos do candidato; LGPD) — RB-186 — `validacao/n8n/N8N-N2.md:79`
- N2-144 · Graph Sync — Dispatcher (`67dWSoWEPUGTX5mA`) · inativo · TI (grafo de código) — `validacao/n8n/N8N-N2.md:83`
- N2-145 · Graph Sync — GitHub Webhook (`MsApP0iJjEe7zEbr`) · inativo · TI (grafo de código) — `validacao/n8n/N8N-N2.md:84`
- N2-146 · Graph Sync — Heartbeat Monitor (`qWH83goQCASyCXJW`) · ativo · TI; ativo com nó solto (falha antes de checar) — `validacao/n8n/N8N-N2.md:85`
- N2-147 · HTTPS [importantes] (`SMnuQ01hl3WyG3bf`) · inativo · utilitário de consulta — `validacao/n8n/N8N-N2.md:86`
- N2-148 · Infra Health Guard → WhatsApp Alert v2 (`KUt5IKW1On1fRcp1`) · ativo · monitoria de TI; fica no n8n — `validacao/n8n/N8N-N2.md:87`
- N2-149 · ING-ASIA-CATALOG (`VFUpORfuMJ9JrFGD`) · ativo · catálogo Asia → Gifts (roda todo dia); fica no n8n — `validacao/n8n/N8N-N2.md:88`
- N2-152 · Integração Dropbox (`VWrj0U4IzN5X9gAd`) · inativo · teste — `validacao/n8n/N8N-N2.md:91`
- N2-153 · KITS - ENRIQUECER DIMENSOES DIARIO (`TI1uvqVI1uRAKrMu`) · inativo · catálogo (dimensões de kits no Gifts) — `validacao/n8n/N8N-N2.md:92`
- N2-155 · Listar Fornecedores Bitrix24 (`0lT7o21N5DIOwBG6`) · inativo · utilitário sem gatilho — `validacao/n8n/N8N-N2.md:94`
- N2-158 · mantem bitrix atualizado (`CRQUvluvNo6GxnUy`) · inativo · espelho Bitrix → banco de teste — `validacao/n8n/N8N-N2.md:97`
- N2-167 · notificação-lanche (`qoDmKHa9pZaSVTOB`) · inativo · rotina interna (lanche da equipe, DP V3) — `validacao/n8n/N8N-N2.md:106`

## Números e achados gerais

**Números desta extração**

- Fluxos lidos nos dois relatórios: **170** (N1: 85; N2: 85). Na jornada: **103** (N1: 46; N2: 57) — 70 ativos, 28 inativos, 5 arquivados. Fora da jornada: **67** (N1: 39; N2: 28).
- Fluxos por passo (linha completa + linha cruzada): P01: 22+1 · P02: 0+1 · P04: 0+1 · P06: 0+1 · P07: 3+0 · P10: 0+1 · P13: 0+1 · P14: 2+1 · P15: 5+2 · P16: 3+0 · P18: 4+0 · P20: 2+1 · P21: 5+4 · P22: 3+1 · P23: 7+1 · P24: 1+1 · P26: 7+5 · P27: 5+1 · P31: 2+0 · P32: 1+0 · P32b: 4+2 · P33: 0+1 · P34: 2+1 · P35: 5+0 · P36: 6+3 · P37: 0+1 · P38: 4+0 · P39: 3+4 · P40: 4+2 · P41: 0+1 · P42: 0+2 · P45: 3+0.
- Cartão do plano: **65** fluxos citados pelo plano; **17** cobertos só pela função (N1-4, N1-5, N1-33, N1-34, N1-38, N1-42, N1-47, N1-60, N1-69, N1-70, N1-82, N2-95, N2-100, N2-110, N2-156, N2-157, N2-159); **18** sem cartão — NÃO VERIFICADO (N1-50, N1-57, N1-78, N2-90, N2-91, N2-106, N2-122, N2-134, N2-138, N2-141, N2-143, N2-151, N2-163, N2-165, N2-166, N2-168, N2-169, N2-170); **3** "não construir" pela DD-06 (N2-112, N2-113, N2-124).
- Totais do n8n segundo os relatórios: **305 fluxos** (`validacao/n8n/N8N-N1.md:5`); 51 arquivados, 254 não arquivados, 137 ativos (`validacao/n8n/N8N-N2.md:5`). Faixa N1: 40 ativos, 30 inativos, 15 arquivados, 60 dependem do Bitrix (`validacao/n8n/N8N-N1.md:11`). Faixa N2: 43 ativos, 58 dependem do Bitrix (`validacao/n8n/N8N-N2.md:10`).

**Achados transversais (padrões de defeito)**

1. **Numeração diferente entre N1 e N2.** O N1 conta sobre os 305 (com arquivados); o N2 conta só os não arquivados (`validacao/n8n/N8N-N2.md:3-5`). Por isso "N2-144" (Graph Sync — Dispatcher) é a posição 170 da lista completa (`validacao/n8n/N8N-N4.md:5`). Consequência: as posições 71–85 da lista de não arquivados (de `Campeonato 100 + 100` a `cerebro-daily-digest`, `validacao/n8n/lista-200-nome-asc.tsv:71-85`) **não estão em N1 nem em N2**; entre elas há fluxos ativos da jornada (`Cancelar Corrida Lalamove`, `Cancelar Pedido SPOT`, `Cancelar Pedido XBZ via Bitrix24`, `Captação de lead - Linkedin`), lidos no N5 (`validacao/n8n/N8N-N5.md:39-42`). Ficam fora deste arquivo por regra do pedido (insumo = N1 e N2).
2. **Webhook sem assinatura/autenticação.** N1: todos os 40 gatilhos de webhook da faixa, em 35 fluxos (`validacao/n8n/N8N-N1.md:246`); N2: os 51 fluxos com webhook, 37 ativos (`validacao/n8n/N8N-N2.md:218`). Mais sensíveis: N1-3 (paga), N1-8, N1-49 (marca PAGO, aceita qualquer site), N1-40 (status de entrega), N1-44..46 (cadastro em massa), N2-162 → N2-164 (NF).
3. **Segredo escrito no nó** (fora do cofre de credenciais): 70 dos 85 fluxos do N1 (`validacao/n8n/N8N-N1.md:18`) e cerca de 70 do N2 (`validacao/n8n/N8N-N2.md:10`). Casos graves: chave "service_role" do Supabase da VPS no nó «Parse» do N1-40 (`validacao/n8n/N8N-N1.md:218`); client_id/client_secret das 3 contas Bling no N1-60 (`validacao/n8n/N8N-N1.md:231`); senha da Rodonaves em N1-10, N1-40, N2-94; tokens e client_secret do Bling guardados numa tabela de banco de teste (N2-160/161, `validacao/n8n/N8N-N2.md:213`); cookie de sessão do Instagram (N2-134, `validacao/n8n/N8N-N2.md:196`).
4. **URL de teste/homologação em produção:** cotação Lalamove do Painel de Compras no sandbox (N2-96, `validacao/n8n/N8N-N2.md:35`); Jamef no ambiente `api-qa` (N2-94, `validacao/n8n/N8N-N2.md:33`).
5. **Chamada a serviço sem credencial:** servidor MCP de deploy da Cloudflare (N1-29, `validacao/n8n/N8N-N1.md:54`); função do Supabase da VPS sem chave (N1-65, `validacao/n8n/N8N-N1.md:90`); MCP do Bitrix sem cabeçalho de autenticação (N2-86, `validacao/n8n/N8N-N2.md:25`); servidor de terceiro por http sem TLS (N2-135, `validacao/n8n/N8N-N2.md:74`); N2-162 chama o N2-164 sem autenticação (`validacao/n8n/N8N-N2.md:101`).
6. **UPDATE sem filtro:** não aparece em N1 nem em N2. O plano registra o caso em N3-219 (`PIX - Validacao` valida todas as chaves), `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md:494` (§7, tabela de achados do legado) — NÃO VERIFICADO aqui. Correlato no N1: nó solto do N1-7 que apaga empresas duplicadas (`validacao/n8n/N8N-N1.md:32`); N1-34 e N2-90 apagam e regravam endereço (`validacao/n8n/N8N-N1.md:59`, `validacao/n8n/N8N-N2.md:29`).
7. **Dinheiro sem trava:** N1-3 grava a marca do pagamento no Redis e nunca a consulta (`validacao/n8n/N8N-N1.md:28`, C2 em `:173`); paga na chave digitada (C1, `:172`); N1-49 marca PAGO por endereço aberto (C3, `:174`); N2-125 e N2-126 mandam o mesmo comprovante por dois caminhos (`validacao/n8n/N8N-N2.md:147`); N2-131 "confirma" a chave PIX pelo WhatsApp (`:148`); N2-169 manda chave PIX num chat (`:149`); N2-98 taxa de prioridade sem teto (`:150`).
8. **Mês fixo no código (para em janeiro):** N1-22 (`validacao/n8n/N8N-N1.md:47`), N2-150 (`validacao/n8n/N8N-N2.md:89`); N2-99 tem a agenda mensal solta (`validacao/n8n/N8N-N2.md:38`). Planilha Google como fonte de pedido/OC/vendas: C4 (`validacao/n8n/N8N-N1.md:175`) e `validacao/n8n/N8N-N2.md:155`.
9. **Nó solto ou fluxo quebrado:** N1-6 (gatilho desligado, nós inexistentes, `validacao/n8n/N8N-N1.md:31`); N2-98 ramo agendado (`validacao/n8n/N8N-N2.md:37`); N2-105 para quando há anexo (`:44`); N2-146 heartbeat (`:85`); N2-151 só gatilho (`:90`); N2-160 rascunho não ligado à emissão (`:99`); N2-170 nós sem ligação (`:109`).
10. **Gravação no lugar errado:** N1-76 apaga o campo na SPA 2018 em vez da 2212 (`validacao/n8n/N8N-N1.md:101`); N2-137 grava na SPA 206 em vez da 2006 (`validacao/n8n/N8N-N2.md:76`); N2-128 grava o erro no cartão 0 (`validacao/n8n/N8N-N2.md:67`).
11. **IA chamada fora do Fator X** (RN-28/RN-29, plano-D27): N1-7 (OpenAI), N1-43 e N1-66 (Gemini), N1-18/19 (DeepSeek) — C7 (`validacao/n8n/N8N-N1.md:178`); N2-88, N2-111, N2-134 (`validacao/n8n/N8N-N2.md:156`).
12. **Avisos pelo chat do Bitrix com destinatários escritos no código** (contra DD-42/DD-03): C9 (`validacao/n8n/N8N-N1.md:180`); N2-114, 123, 165–170, 106, 119–121, 136 (`validacao/n8n/N8N-N2.md:154`).
13. **Empresa criada no Bitrix sem passar pelo Singu** (contra Parte 2.1/DD-46): C6 (`validacao/n8n/N8N-N1.md:177`); N2-157 e N2-134 (`validacao/n8n/N8N-N2.md:158`). Transportadora sem papel próprio: C11 (`validacao/n8n/N8N-N1.md:182`).
14. **Mudanças depois de 30/11 (DD-24):** N1-22 em 01/12 e outros 7 do N1 (C5, `validacao/n8n/N8N-N1.md:176`); N2-164 alterado e testado à mão em 05/12 (`validacao/n8n/N8N-N2.md:103`); N2-96, N2-100 e N2-118 criados/alterados de 02 a 04/12 (`validacao/n8n/N8N-N2.md:35`, `:39`, `:57`); N2-114 e N2-123 alterados em 04/12 (`:53`, `:62`).
15. **Ambientes de fora da empresa:** portal Bitrix de outra empresa (N1-51, `validacao/n8n/N8N-N1.md:76`; N2-88, `validacao/n8n/N8N-N2.md:27`); servidor de terceiro (N2-134, N2-135, `validacao/n8n/N8N-N2.md:162`).
16. **Contra decisão do dono, ainda ativos:** Negócio Distribuído N2-112, 113, 124 (DD-06, `validacao/n8n/N8N-N2.md:17`); rodízio anual por lista N2-159 (DD-41, `:152`); atraso em dias corridos N2-123 (`:153`).
17. **Uso real visível (histórico só desde 04/12):** N1-40 com 239 execuções em 2 h (`validacao/n8n/N8N-N1.md:65`); N1-22, N1-29, N1-37 e N1-48 rodando (`:47`, `:54`, `:62`, `:73`); N2-114, N2-123, N2-162, N2-164, N2-149, N2-150 rodam e N2-135 e N2-86 têm erro diário (`validacao/n8n/N8N-N2.md:11`). "0 execuções visíveis" não prova que o fluxo está parado (`validacao/n8n/N8N-N2.md:6`).
18. **Correções aos estudos anteriores** feitas pelo N2: N2-160 não emite (a NF sai pelo N2-164 e N2-161) e, no N2-142, o vendedor só cai no usuário 1 quando não está na lista fixa de 7 (`validacao/n8n/N8N-N2.md:12-13`).
19. **Plano de replicação:** a faixa "NF (N2-114, 160–164)" do §9 inclui o N2-163, que é o Normalizador do Singu, não NF (`capitulos/anexo-PLANO-REPLICACAO-BITRIX.md:544`, §9).
