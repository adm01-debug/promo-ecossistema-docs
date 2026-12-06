# COB-C2 — Cobertura: DP "Gestão Total 5X1" e "Cargos e Salários", Bitrix24 Vision360 e Projeto Bitrix 2026 (44 + modelos de tarefas)

Leitor: dono e redator do manual. Pasta-base no servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\` (abaixo, os caminhos começam depois dela).
As planilhas de tarefas por pessoa estão em `Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\` (a da coordenação SP em `...\Time de São Paulo\`); a lista de ideias do dono ("Visionário") está na mesma pasta de Rio Verde.
Cópias de leitura: `~/projetos/_tmp/claude/manual/validacao/srv/C2/` (`raw/` = cópia, `txt/` = texto; o número do arquivo é o mesmo da lista da seção 3).
Comparação feita com `~/projetos/_docs/ECOSSISTEMA/` (manual v1.1, `sistemas/`, `anexos/`) e com as regras do dono de 25–26/11 (`claude-planos-00-README.md`).

---

## 1. Resumo

**Fatia: 465 caminhos no servidor.**

| Situação | Quantos |
|---|---|
| Arquivos únicos (nome + tamanho) | **370** |
| — lidos integralmente | **167** (155 documentos da Promo e 12 textos curtos de terceiros) |
| — lidos por estrutura/cabeçalho, com motivo | **162** (livros, e-books e apostilas de terceiros; manuais, catálogos e inventários de API de fornecedor) |
| — PDF só com imagem (fluxogramas HEFLO), já classificados no manual | **20** |
| — não relidos porque já estão citados no manual (conferido por grep) | **15** |
| — ilegíveis (PDF protegido ou .doc corrompido), classificados pelo nome; todos de terceiros | **5** |
| — abertos e não aproveitados por serem conteúdo pessoal do dono | **1** |
| Duplicatas do mesmo arquivo em outra pasta, cobertas pela leitura do original | **70** |
| Excluídos sem abrir (`Bitrix24\2022\Salesforce`: religião, time, hobby e contatos) | **25** |

**Segredos encontrados (não copiados):** há segredo em `Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ASIA.txt`, em `...\Spot\API\Spot.txt` e em `...\XBZ\XBZ.txt` (achado C2-31).

**O que a fatia é:** "Gestão Total 5X1" é uma biblioteca de estudo do dono: livros e e-books de terceiros (G4, Falconi, EAG, OKR, PDI, BPMN, CX). Nenhum desses arquivos fala da Promo; o aproveitável são os glossários e os modelos. Em "Papel de cada ferramenta", 24 dos 27 arquivos são cópias em branco do modelo. O material novo e útil está em `Projeto Bitrix 2026\44 - Material a Processar`, onde ficam as listas de tarefas e rotinas por pessoa de 2023–2024 e a lista de ideias do dono, e em `000 - Gestão de Atividades - Cadastros - Modelos`, onde estão os modelos de mensagens, alertas e tarefas.

**Os 5 achados mais importantes**
1. **C2-02 — Alertas e relatórios automáticos que o dono desenhou, com dia, hora e destinatário.** O manual não tem nenhum deles. Exemplos: segunda às 07h, contas a pagar e a receber da semana; aviso de boleto 1 dia antes, no dia e em atraso; relatório diário de vendas; relatório semanal de **pedidos entregues sem faturamento**, que protege o P40; relatório semanal de pedidos com pendência de produção; banco de horas semanal.
2. **C2-01 — Biblioteca de mensagens-modelo por departamento.** É a lista de mensagens que Compras, Logística e Financeiro mandam todo dia por WhatsApp, e-mail e chat interno. Deve virar modelo no Zapp Web V2.
3. **C2-05 — Medidas disciplinares com prova, que é a ponte entre o monitoramento e o DP.** São advertências verbais com trecho de vídeo e áudio ou print de PC ou celular, com cópia para o DP, a direção e o coordenador. Vêm junto com o termo de ciência de monitoramento, que inclui áudio, e a proibição de celular no expediente. O DP V3 tem a tela, mas o manual não liga Sentinela e Visão a ela nem registra a regra.
4. **C2-03 — Rotina de TI e segurança.** Inclui: testes diários de internet, câmeras, VoIP e Zapp; backup semanal; troca de senha a cada 3 meses; 2 etapas em tudo; bloqueio de pendrive e de exportação; celular pessoal fora dos sistemas. O manual diz que TI "não tem sistema" e não descreve a rotina.
5. **C2-08 — "Frete grátis para todo o Brasil", em `A Promo Brindes.docx`.** O manual não tem essa regra e a RN-01 trata o frete à parte. É uma pergunta ao dono, e a resposta muda preço, comissão e cotação de frete.

Também relevante: o critério de promoção do Comercial (C2-06), a regra "O.S. e compra no mesmo dia em que o vendedor envia" (C2-10), a cadeia de custódia de carga por ônibus (C2-11), as cidades atendidas por transportadora (C2-12) e o papel das ferramentas Google e a decisão D59 do Google Vault, ausente no manual (C2-07).

---

## 2. Achados

Tipos: LACUNA (o manual não tem), CONTRADIÇÃO, DIVERGÊNCIA HISTÓRICA (documento antigo diverge de regra ou decisão mais nova; não é erro), MELHORIA.

### C2-01 · LACUNA · Biblioteca de mensagens-modelo por departamento
- **Onde entra:** Parte 7 §5 (envios por fora do Zapp) e ficha do Zapp Web V2 (Parte 6 §2); Partes 4.6, 4.7, 4.13 e 4.14; passos P21–P24, P26–P27, P40 e P42.
- **O que os documentos dizem:**
  - `Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\` traz listas de modelos de mensagem por canal e departamento: `Modelos - Whatsapp - Templates.xlsx`, `Modelos - E-mails - Templates.xlsx`, `Modelos - Bate Papo Interno - Bitrix.xlsx`, `00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\00 - Modelos - Templates - Mensagens.xlsx`, `Gestão de Atividades.xlsx` e `Modelos - Atividades - Templates.xlsx`.
  - Os modelos:
    - comprovante de pagamento para XBZ, Spot, Asia Import, Só Marcas e União Brindes/Pontual;
    - O.S. para gravadora e O.S. de produção para fabricante;
    - troca por defeito, devolução por defeito e devolução por arrependimento na XBZ;
    - cotação de produto, de gravação, de impressão DTF e de frete;
    - "verificar se o fornecedor tem estoque";
    - "verificar se a transportadora atende a cidade e qual o prazo";
    - aviso de entrega (pós-venda);
    - "verificar a data ideal para faturar o pedido";
    - envio de NF de faturamento;
    - acompanhamento de orçamento, com "criar vários modelos";
    - acompanhamento de O.S. no fornecedor;
    - pedido de insumo ligado ao cadastro de produtos.
  - A coluna DEPARTAMENTO diz quem manda cada mensagem: COMPRAS, LOG/COMPRAS, LOG, FINANCEIRO – FATURAMENTO/CONTA A RECEBER e COMERCIAL.
- **Texto para colar (Parte 7 §5, depois da tabela):**
  > **Mensagens-modelo por departamento (desenho do dono, servidor `000 - Gestão de Atividades - Cadastros - Modelos`).** O Zapp Web V2 deve ter, por departamento, os modelos que a equipe já usava.
  > - **Compras:** comprovante de pagamento por fornecedor (XBZ, Spot, Asia, Só Marcas, União/Pontual), O.S. para a gravadora, O.S. para o fabricante, cotação de produto, gravação e DTF, consulta de estoque, troca e devolução na XBZ (defeito ou arrependimento) e acompanhamento de O.S.
  > - **Logística:** cotação de frete, "a transportadora atende esta cidade? qual o prazo?" e aviso de entrega ao vendedor.
  > - **Financeiro:** envio da NF de faturamento e combinação da data ideal de faturamento com o cliente.
  > - **Comercial:** acompanhamento de proposta, com vários modelos.
  >
  > Quem manda é o sistema do passo (Supply, Loggi, Finance, Champions), sempre por dentro do Zapp. **[A CONSTRUIR]**, porque a validação não achou esse catálogo de modelos nos sistemas.

### C2-02 · LACUNA · Alertas e relatórios automáticos com dia, hora e destinatário
- **Onde entra:**
  - Parte 5.11 (régua de prazos), numa tabela nova "Alertas e relatórios automáticos";
  - P40, Partes 4.13 e 4.14 e P24;
  - DD-08 (painel da diretoria), como conteúdo mínimo do painel.
- **O que o documento diz:** `Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Bate Papo Interno - Bitrix.xlsx`, linhas 23–37. No arquivo, "SEO" quer dizer o diretor (CEO).
  - Segunda-feira às 07h: relatório de contas a pagar da semana, para Contas a Pagar.
  - Segunda-feira às 07h: relatório de contas a receber da semana, para Faturamento e Contas a Receber.
  - Boletos a pagar: aviso 1 dia antes do vencimento, aviso no dia e aviso diário de atraso.
  - Atraso de pagamento de cliente (boleto ou data combinada): aviso a Faturamento e Contas a Receber.
  - Diariamente: relatório de vendas individual para o vendedor e individual e geral para a direção.
  - Semanalmente: pedidos com pendência de produção, para o vendedor, o coordenador de Compras e a direção.
  - Semanalmente: **pedidos entregues sem faturamento**, para a direção, a Diretora Financeira e o responsável pelo faturamento. Pela definição do arquivo, "sem faturamento" é sem NF de faturamento e sem agendamento de pagamento.
  - Semanalmente: banco de horas e espelho de ponto individual, para o colaborador e o DP.
  - Em tempo real: confirmação de que o material chegou na logística interna de SP, "validar se não houve furto ou extravio de volumes pelos motoristas de aplicativo".
  - Avisos ao vendedor: entrega do pedido (pós-venda), falta de produto no fornecedor e mudança de etapa do pedido (compra, gravação, transporte).
- **Texto para colar (Parte 5.11, nova tabela):**
  > **Alertas e relatórios automáticos (desenho do dono, planilha `Modelos - Bate Papo Interno - Bitrix.xlsx`).**
  >
  > | Quando | O quê | Para quem | Sistema que deve gerar |
  > |---|---|---|---|
  > | Segunda-feira, 07h | Contas a pagar da semana | Contas a Pagar | Finance |
  > | Segunda-feira, 07h | Contas a receber da semana | Faturamento e Contas a Receber | Finance |
  > | 1 dia antes, no dia e a cada dia de atraso | Boleto a pagar vencendo ou vencido | Contas a Pagar | Finance |
  > | Diário | Vendas do dia: individual para o vendedor, geral para a direção | Vendedor e direção | Champions |
  > | Semanal | Pedidos com pendência de produção | Vendedor, coordenador de Compras, direção | Champions/Supply |
  > | Semanal | **Pedidos entregues sem faturamento** (sem NF de venda e sem pagamento agendado) | Direção, Diretora Financeira, faturamento | Champions + Finance (protege o P40) |
  > | Semanal | Banco de horas individual | Colaborador e DP | DP V3 |
  > | Tempo real | Volume entregue por motorista de aplicativo chegou? | Compras/Logística | Loggi + Estoki |
  >
  > **[A CONSTRUIR]** em todos. O relatório "entregue sem faturamento" é o controle que impede que um pedido entregue fique sem nota e sem cobrança.

### C2-03 · LACUNA · Rotina de TI e segurança da informação
- **Onde entra:** Parte 4.15 (linha "Tecnologia e Sistemas"), Parte 5.7 (Coordenação de Tecnologia e Processos) e Parte 5.10, que reforça a regra "nenhuma informação sai do sistema".
- **O que os documentos dizem:** `Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia 2.xlsx`. Abner é coordenador de Tecnologia; a versão sem "2" é um subconjunto deste arquivo.
  - Rotina diária: reiniciar as internets e os servidores de RV e de SP; testar as câmeras.
  - Testes diários: as 2 internets de RV e as 2 de SP, as câmeras de RV e de SP, o VoIP e o Zapp Web de RV; conferir se o celular do WhatsApp de RV fez backup.
  - Backup do servidor toda semana, com cópia na nuvem e "lixeira" no servidor local.
  - Agendas de manutenção:
    - limpeza mensal de monitores e teclados;
    - limpeza de cabos a cada 6 meses;
    - manutenção preventiva de PCs, celulares e impressoras em RV e em SP;
    - nobreaks nos servidores e no rack.
  - Segurança:
    - trocar todas as senhas a cada 3 meses;
    - verificação em 2 etapas em todos os Gmails, no Zapp Web, no Bitrix e no Poli/Whaticket;
    - bloquear pendrive e HD externo em todos os PCs;
    - **proibir exportação** no Bitrix, Zapp Web, Polichat, Whaticket e Contatos do Gmail;
    - desconectar celulares pessoais do Bitrix e do Whaticket e bloquear o acesso por celular;
    - bloquear o Gmail fora da empresa;
    - revisar a política de acesso ao servidor ("quem tem acesso ao quê");
    - "protocolos de segurança validados semanalmente" para o Bitrix, o Zapp Web, o servidor na nuvem e o Gmail.
  - `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`, na mesma pasta, acrescenta: "criar termo de recebimento de senhas", termo de monitoramento do celular corporativo, Windows Hello em todos os PCs e o "Departamento de Controladoria e Produtividade", que acompanha câmeras, telefones e PCs.
- **Texto para colar (Parte 4.15, coluna "ALVO / situação" da linha Tecnologia, e Parte 5.7):**
  > **Rotina de TI (desenho do dono, 2023–2024):**
  > - **Diário:** testar as internets (2 em RV e 2 em SP), as câmeras, o VoIP e o Zapp; conferir o backup do WhatsApp.
  > - **Semanal:** backup do servidor com cópia na nuvem; revisão dos protocolos de segurança.
  > - **Mensal:** limpeza dos equipamentos.
  > - **A cada 3 meses:** troca de todas as senhas.
  > - **Sempre:** verificação em 2 etapas em todas as contas; pendrive e HD externo bloqueados; nenhuma exportação de dados (Zapp, CRM, contatos); nenhum celular pessoal ligado aos sistemas; acesso ao servidor revisado e documentado; termo de recebimento de senhas assinado.
  >
  > **Hoje [A CONSTRUIR]:** não há sistema de TI. Os testes e alertas podem ficar no Sentinela V2; o checklist e as evidências, num funil de TI do Task Gifts. As regras de exportação e de 2 etapas valem para todos os sistemas novos (regra do dono "nenhuma informação sai do sistema").

### C2-04 · LACUNA · Regras de conduta que valem para todos os cargos
- **Onde entra:** Parte 5.10 (Regras que valem para todos os cargos) e DP V3 (regulamento interno).
- **O que os documentos dizem:**
  - `...\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Andrielle - Comercial.xlsx`, aba "Virtudes – Skills":
    - "Não emendamos feriados (compensação de horas)";
    - "Proibido o uso de celular no horário de expediente";
    - "Anotar tudo, jamais confiar na cabeça";
    - "Ser pontual";
    - "Cuidado com conversas que não sejam relacionadas ao trabalho".
  - `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`:
    - não tirar folga nos feriados municipais de Rio Verde em 2024;
    - regulamentos de segredos comerciais (clientes, fornecedores, processos), industriais e administrativos;
    - política de uso do armário pessoal em SP;
    - manual de conservação e carregamento diário dos celulares da empresa.
- **Texto para colar (Parte 5.10, novas linhas):**
  > | **Feriados e compensação** | Não se emenda feriado; a ausência é compensada no banco de horas. Feriado municipal de cada polo (RV ou SP) segue o calendário que o dono definir para o ano | Planilhas de tarefas 2023–24 (servidor); **confirmar com o dono** |
  > | **Celular e conversas** | Celular pessoal não é usado no expediente; o celular da empresa é recarregado e conservado conforme o manual de uso | Idem |
  > | **Segredo do negócio** | Clientes, fornecedores, preços e processos são confidenciais (regulamentos de segredo comercial, industrial e administrativo); senhas são entregues com termo de recebimento | Lista de ideias do dono (servidor); regra "nenhuma informação sai do sistema" |

### C2-05 · LACUNA · Medidas disciplinares com prova do monitoramento
- **Onde entra:**
  - Parte 4.15 (Departamento Pessoal), Parte 5.7 e Parte 5.10;
  - fichas do DP V3, do Sentinela V2 e do Visão V2 na Parte 6, com a integração Sentinela/Visão → DP na Parte 7;
  - DD-03.
- **O que os documentos dizem:**
  - `...\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Bate Papo Interno - Bitrix.xlsx`, linhas 41–44, tem modelos de "Advertência Verbal" por quatro motivos:
    - conversa paralela, com trecho do vídeo com áudio;
    - uso indevido do computador, com print;
    - uso indevido do celular corporativo, com print;
    - uso do celular pessoal, com trecho do vídeo.
  - A advertência vai para o colaborador, o DP, a direção e o coordenador.
  - `...\44 - Material a Processar\10 - Material a Processar\Glossário - Vocabulário - Joaquim - Gestor.xlsx` traz o termo "Medidas Disciplinares Gradativas".
  - O Visionário pede três coisas:
    - "melhorar o termo de ciência de monitoramento, avisando sobre monitoramento de áudio";
    - "colocar monitoramento de áudio e vídeo nas placas";
    - "criar termo de monitoramento do celular corporativo".
  - O manual registra no DP V3 a tela `/medidas-disciplinares` como [PARCIAL] (Parte 6, linha "Vida funcional"; `sistemas/Departamento_Pessoal_V3.md:109`). Não registra a regra nem a ligação com o monitoramento.
- **Texto para colar (Parte 4.15, linha Departamento Pessoal, e ficha do Sentinela V2):**
  > **Medidas disciplinares gradativas (desenho do dono).**
  > - A ordem é advertência verbal, depois escrita, depois suspensão.
  > - Toda advertência anexa a prova: trecho de vídeo e áudio do Visão V2, ou print do PC ou do celular corporativo do Sentinela V2.
  > - Vai para o colaborador, que dá ciência por link no DP V3, com cópia para o DP, o coordenador e a direção.
  > - Motivos padrão: conversa paralela, uso indevido do computador, uso indevido do celular corporativo e uso do celular pessoal no expediente.
  >
  > **Pré-condição:** cada colaborador assina o termo de ciência de monitoramento, que inclui áudio, e o termo do celular corporativo, com aviso nas placas.
  >
  > **Hoje:** a tela do DP V3 é [PARCIAL]; o envio da prova do Sentinela e do Visão para o DP é [A CONSTRUIR]. Validar com o jurídico antes de usar áudio.

### C2-06 · LACUNA · Critério de promoção e plano de carreira
- **Onde entra:** Parte 5 (seção nova "Carreira" ou Parte 5.2 Comercial); ficha do DP V3; linha da Parte 6 "People Hub: carreira e talentos — não existe no DP V3".
- **O que os documentos dizem:**
  - `Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Comercial.xlsx`: para subir de cargo são necessários "3 meses seguidos vendendo acima de X R$ + cursos (PDI) + análise positiva de superiores + tempo de casa". O valor X está em branco, e a coluna de salário está vazia em todos os PCS 2026.
  - O Visionário pede: "Criar e implantar Plano de Cargos e Salários", "Plano de carreira para os melhores colaboradores", "Colocar no holerite o departamento", "Teste de recrutamento e seleção para cada cargo" e "Padrão de fit cultural".
- **Texto para colar (Parte 5, seção nova "Carreira e promoção"):**
  > **Promoção (desenho do dono no PCS Comercial 2026).** Para subir de nível, o vendedor precisa cumprir quatro condições ao mesmo tempo:
  > 1. 3 meses seguidos com venda acima da meta do nível (valor a definir pelo dono);
  > 2. os cursos do seu PDI concluídos;
  > 3. avaliação positiva dos superiores;
  > 4. tempo mínimo de casa.
  >
  > Os outros departamentos seguem o mesmo modelo, com o indicador de cada área. Os planos de cargos e salários por departamento estão no servidor (`Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes`); faltam os valores.
  >
  > **Hoje [A CONSTRUIR]:** não há carreira, PDI ligado à promoção nem teste por cargo no DP V3. **Pendente do dono:** valor de X por nível e tempo mínimo de casa.

### C2-07 · LACUNA · Papel das ferramentas Google Workspace e decisão D59 (Google Vault)
- **Onde entra:**
  - Parte 6, nova linha em "Plataforma" ou "Ferramentas de escritório";
  - Parte 2.1, na linha "Identidade e acesso" e numa linha nova "Arquivos de trabalho";
  - Parte 10.1, para a D59.
- **O que os documentos dizem:** `Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\`:
  - `Gmail.docx`: enviar e receber e-mail;
  - `Google Calendar.docx`: espelhar o calendário do Bitrix;
  - `Google Drive.docx`: armazenamento individual e por departamento, e compartilhamento;
  - `Google Documentos` e `Google Planilhas`: edição;
  - `Google Contacts.docx`: em branco.
  - A lista de tarefas do coordenador de TI pede usar o Drive para os documentos da empresa ("aliviando o armazenamento do Bitrix") e criar pastas no Drive de tabelas e catálogos de fornecedores e de fotos de produtos por categoria, para vendedores e compradores.
  - O manual usa o Workspace só como login (plano-D36).
  - A regra do dono **D59**, "Google Vault (licença por usuário) para reter e-mail/Drive por 5 anos — sim, todos os usuários" (`claude-planos-00-README.md` §7), **não aparece no manual**: o grep por "Vault" só acha outros contextos.
- **Texto para colar (Parte 6, linha nova):**
  > | Ferramentas de escritório | **Google Workspace** | Login único de todos os apps (D36); Gmail (lido pelo Fuxico para o Champions, DD-15); Drive como pasta de arquivos de trabalho por pessoa e por departamento (tabelas e catálogos de fornecedores, fotos de produtos), **sem dado mestre** (cliente, produto e pedido ficam no sistema dono, Parte 2); Agenda; Documentos e Planilhas para edição. **Google Vault** guarda e-mail e Drive de todos os usuários por 5 anos (D59) | Todos | [CONSTRUÍDO] login; Vault NÃO VERIFICADO |
- **Texto para colar (Parte 10.1, linha nova):**
  > | D59 | Retenção de e-mail e Drive | Google Vault para todos os usuários, 5 anos | `claude-planos-00-README.md` §7 |

### C2-08 · DIVERGÊNCIA HISTÓRICA (pergunta ao dono) · "Frete grátis para todo o Brasil" e o perfil da empresa
- **Onde entra:** Parte 1.1 (A ideia central), P35 (cotar o frete final) e RN-01 (comissão "sem frete"); Parte 10.2, como DD nova.
- **O que o documento diz:** `Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\A Promo Brindes.docx`, um perfil da empresa sem data, com texto aparentemente gerado por IA a partir do dono. Afirma:
  - "também conhecida como Brasil Marcas";
  - só B2B, sem pessoa física (o manual já diz B2B, linha 98);
  - valor central: experiência do cliente, inspirada no "jeito Disney", "mesmo com prejuízo financeiro";
  - 17 departamentos;
  - a Controladoria analisa as finanças e acompanha as câmeras;
  - o Manuseio põe um cartão com QR Code na caixa;
  - fornecedores: XBZ principal, Spot em segundo, Só Marcas e Asia;
  - **"frete grátis para todo o Brasil"**, com ônibus e Blablacar em emergência e Lalamove em SP.
  - O manual não tem a regra de frete grátis (grep "frete grátis", "frete gratuito" e "frete por conta": 0). A RN-01 calcula a comissão "sobre a venda sem frete" e o P35 pede aprovação de toda cotação de saída.
- **Texto para colar (Parte 10.2, DD nova):**
  > | **DD-nova (frete)** | O frete de entrega ao cliente continua **grátis para todo o Brasil**, embutido no preço, como diz o perfil da empresa no servidor (`A Promo Brindes.docx`)? Ou é cobrado à parte? | Registrar a política e onde o custo entra: Gifts (preço do orçamento), Champions (comissão sem frete, RN-01) e Loggi (cotação aprovada, P35) | O manual não diz se o cliente paga frete; isso muda preço, margem, comissão e a aprovação da cotação |

### C2-09 · LACUNA · Cartões que vão na caixa e na nota
- **Onde entra:** P36 (Manuseio e Embalagem, Parte 4.11) e P37 (Expedição – Saída, Parte 4.12).
- **O que os documentos dizem:**
  - `A Promo Brindes.docx`: o Manuseio coloca um **cartão com QR Code**.
  - `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`: "Fazer 02 cartões para grampear nas notas: 01 de agradecimento (igual já usávamos) e outro de alerta: se o motorista tiver alguma dificuldade na entrega, liga pra gente".
  - O mesmo arquivo pede caixas-padrão personalizadas GG, G, M e P com QR Code e envelopes personalizados para presentes.
  - No manual, "cartão de agradecimento" dá 0 ocorrências.
- **Texto para colar (Parte 4.11, Manuseio, item novo):**
  > **Cartões padrão (desenho do dono):** dentro da caixa, cartão de agradecimento com QR Code, que leva ao WhatsApp do vendedor ou à pesquisa de satisfação. Grampeado na nota, cartão de alerta ao motorista: "teve dificuldade na entrega? ligue para nós" e o número da Logística. As caixas-padrão (P, M, G, GG) são personalizadas com a marca e o QR Code. **[A CONSTRUIR]**: incluir os cartões na lista de conferência do Manuseio no Fast e na etiqueta da Expedição no Estoki.

### C2-10 · LACUNA (confirmar com o dono) · "No mesmo dia": O.S., compra e congelamento do pedido
- **Onde entra:** Parte 5.11 (régua de prazos); P19/P20 (fechamento da O.S.), P21/P22 (compra); Partes 4.5 e 4.6.
- **O que os documentos dizem:**
  - `...\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Andrielle - Comercial.xlsx`, rotina diária de Compras: "Colocar em produção o pedido **no mesmo dia** que o vendedor enviou no grupo de compras: fechar arquivo, enviar O.S., comprar na importadora, verificar prazo de produção". Também: "Lançar a data de entrega de cada pedido no calendário da empresa", "Conferir diariamente materiais de evento que precisam ser entregues de qualquer forma" e "Falar com vendedores diariamente revisando prazos".
  - `Tarefas - Matheus - Artes.xlsx` (coordenador de Fechamento de Arquivos): "Fechar O.S. do pedido no mesmo dia que o vendedor enviou".
  - `Tarefas - Time Comercial.xlsx`: só postar no grupo de Compras **depois que o cliente não vai mais mudar modelo, tiragem nem cor**; atenção quando o endereço de entrega difere do de cobrança.
  - O manual tem RN-16 (cotação de Compras em 8 h úteis, layout em 8 h úteis), mas não tem prazo para fechar a O.S. nem para pôr em produção.
- **Texto para colar (Parte 5.11, linhas novas):**
  > | Fechar a O.S. e pôr em produção (comprar) depois que o pedido é liberado | **No mesmo dia útil** (desenho do dono 2023–24; confirmar se vira regra) | Planilhas de rotina de Compras e Artes (servidor) |
  > | Pedido só segue para O.S. e compra | Quando modelo, tiragem e cor estão **fechados com o cliente**; mudança depois disso reabre o pedido | Planilha "Tarefas – Time Comercial" (servidor) |
  > | Pedido de evento (data fixa) | Conferido todo dia por Compras até a entrega | Idem |

### C2-11 · MELHORIA · Cadeia de custódia na logística (ônibus, redespacho e contagem de caixas)
- **Onde entra:** P27 (coleta), P37 e P38 (despacho e rastreio), P41 (conciliação) e P42 (pós-venda); Parte 4.7.
- **O que o documento diz:** `...\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Gaby - Logística.xlsx`, rotina diária:
  - quando a carga vai **por ônibus**, avisar e acompanhar quem põe a mercadoria no ônibus na origem e quem retira no destino;
  - "dobrar a atenção" em ônibus e em **redespacho**, que tem 0 ocorrências no manual;
  - "ficar atenta a mercadorias violadas";
  - conferir com a gravadora e o fornecedor quantas caixas saíram e, na chegada à expedição, quantas chegaram;
  - conferir o valor do sistema da transportadora com a cotação (DACTE × cotação) e anexar o DACTE ao pedido;
  - guardar a data de entrega e **quem recebeu**;
  - avisar o vendedor **imediatamente** quando o material for entregue e pedir a data de faturamento (pós-venda);
  - cadastrar o endereço dos principais fornecedores nos aplicativos de transporte;
  - cadastrar as transportadoras com cidades, rotas e horários.
  - `Tarefas - Náudia - Financeiro e RH.xlsx` acrescenta o checklist "valor da cotação × DACTE × boleto".
- **Texto para colar (Parte 4.7, "Regras e processos do dono", item novo):**
  > **Cadeia de custódia (rotina de Logística 2024).**
  > - Toda passagem de carga tem contagem de volumes na saída e na chegada.
  > - Carga por ônibus ou com redespacho tem um responsável nomeado na origem e outro no destino, avisados e acompanhados.
  > - Mercadoria violada vira ocorrência na hora.
  > - Na entrega, a Logística guarda a data e o nome de quem recebeu, anexa o DACTE ao pedido e avisa o vendedor na hora, que segue o pós-venda e a data de faturamento.
  > - O frete pago é conferido em três: cotação, DACTE e boleto (P41).

### C2-12 · LACUNA · Cidades atendidas por transportadora e transportadora preferida do cliente
- **Onde entra:** Parte 2.1 (dono do cadastro de transportadoras: Singu); ficha do Loggi Flow V2; P26 e P35.
- **O que os documentos dizem:**
  - `Tarefas - Abner - Tecnologia 2.xlsx`: "processo para cadastrar a transportadora e sua relação de cidades atendidas, com filtro por cidade" (ex.: Belo Horizonte mostra todas as transportadoras que atendem) e "linkar clientes às transportadoras favoritas (melhor prazo, menor preço)".
  - `...\44 - Material a Processar\Flow - Programa de Gestão - 2025\Flow - Programa de Gestão - Interligado ao Site.xlsx`: transportadoras por tipo e cidades atendidas.
  - `Tarefas - Diversos - 2024.xlsx`: cadastrar transportadoras e ônibus de SP por cidade.
  - Modelo de mensagem "verificar se a transportadora faz determinada cidade e qual o prazo" (C2-01).
  - No manual, "cidades atendidas" dá 0 ocorrências.
- **Texto para colar (Parte 2.1, linha de transportadoras, e ficha do Loggi):**
  > **Cobertura e preferência.** O cadastro da transportadora (dono: Singu) tem a lista de cidades e UFs atendidas, o tipo (rodoviária, ônibus, aérea, aplicativo) e as rotas e horários. O Loggi filtra por cidade de destino ao cotar. Cada cliente pode ter transportadoras preferidas (melhor prazo, menor preço), guardadas no Singu e sugeridas pelo Loggi no P35. **[A CONSTRUIR]**.

### C2-13 · LACUNA · Calendário e controles do Financeiro e do DP
- **Onde entra:** Partes 4.13 e 4.14, linha Departamento Pessoal da Parte 4.15 e Parte 5.6.
- **O que os documentos dizem:**
  - `Tarefas - Náudia - Financeiro e RH.xlsx` (Financeiro e RH em 2023):
    - "Puxar contas a pagar nas datas **01, 10 e 20** de cada mês e abastecer o calendário de contas a pagar";
    - centralizar todas as faturas (transportadoras, telefone etc.) no e-mail do Financeiro e todos os DACTEs no e-mail da Logística; o segundo vem de `Tarefas - Gaby - Logística.xlsx`;
    - relatório semanal de inadimplência;
    - relatório mensal de comissão dos vendedores;
    - consultar o crédito do cliente novo antes de liberar venda a prazo;
    - negativar, protestar ou judicializar quando necessário (mensal);
    - **espelho de ponto assinado junto com o holerite**;
    - **toda segunda, relatório de horas por e-mail**, com saldo positivo ou negativo;
    - pasta física e digital de cada colaborador com tudo o que foi assinado;
    - baixar diariamente os comprovantes de cada banco.
  - `Tarefas - Danila - Diretora Financeiro.xlsx`:
    - conferir o holerite de todos antes de pagar;
    - conferir impostos e taxas enviados pelo contador antes de liberar o pagamento;
    - **passar o extrato de FGTS mensal a cada colaborador**;
    - conferir o acerto mensal das gravadoras terceirizadas;
    - conferir a folha (salários, vales, comissões, premiações).
  - No manual: "espelho de ponto" 0 ocorrências, "inadimplência" só nos status, sem ciclo 01/10/20 e sem extrato de FGTS.
- **Texto para colar (Parte 4.14, item novo, e Parte 4.15, linha DP):**
  > **Calendário do Financeiro (rotina 2023):**
  > - **Contas a pagar:** levantadas nos dias 01, 10 e 20 de cada mês.
  > - **Faturas:** chegam a um único e-mail do Financeiro; os DACTEs, a um único e-mail da Logística, lidos pelo sistema e não por pessoa.
  > - **Relatórios:** inadimplência toda semana; comissão todo mês.
  > - **Conferências antes de pagar:** holerites e guias de impostos do contador.
  > - **Acerto mensal com cada gravadora terceirizada:** conferido antes de pagar (P32b).
  >
  > **DP:**
  > - **Toda segunda-feira:** relatório de horas para cada colaborador, com saldo do banco.
  > - **Todo mês:** espelho de ponto assinado junto com o holerite; extrato de FGTS entregue a cada colaborador.
  > - **Pasta de cada colaborador:** física e digital, com tudo o que foi assinado.
  >
  > **[A CONSTRUIR]**; o DP V3 tem ponto e documentos (NÃO VERIFICADO se envia o relatório semanal e o extrato de FGTS).

### C2-14 · MELHORIA · Créditos pré-pagos de frete e pagamento a motorista de aplicativo
- **Onde entra:** P27 e P41; Partes 4.7 e 4.14; DD-13 (limite do Lalamove).
- **O que o documento diz:** `...\00 - Modelos - Templates\00 - Modelos - Templates - Tarefas\Modelos - Templates - Tarefas.xlsx` tem os modelos:
  - "Solicitar pagamento – colocar créditos – Lalamove";
  - "Solicitar pagamento – colocar créditos – Melhor Envio";
  - "Solicitar pagamento – motorista aplicativo" e "motorista aplicativo (bônus)";
  - "Enviar comprovante de pagamento – motorista aplicativo".
- **Texto para colar (Parte 4.14, Contas a Pagar):**
  > **Carteiras pré-pagas de frete.** Lalamove e Melhor Envio funcionam com crédito colocado antes. A recarga é um pedido de pagamento da Logística ao Finance, que passa pela alçada, igual a qualquer conta. Pagamento direto a motorista de aplicativo, inclusive bônus, também é pedido da Logística com comprovante devolvido. Ligar ao limite sem aprovação da DD-13.

### C2-15 · MELHORIA · Pedidos do colaborador ao DP (autoatendimento)
- **Onde entra:** Parte 4.15 (Departamento Pessoal) e ficha do DP V3.
- **O que o documento diz:** o mesmo arquivo do C2-14 tem modelos de tarefa:
  - "Solicitar folga", "Envio de atestado", "Solicitar empréstimo pessoal" e "Solicitar desligamento da empresa";
  - para o Financeiro: "Conferir acerto demissional" e "Conferir guia de impostos".
- **Texto para colar (Parte 4.15, linha DP):**
  > **Pedidos que o colaborador abre no DP V3:** folga, atestado, empréstimo pessoal e pedido de desligamento. Cada um tem dono, prazo e resposta registrada. O Financeiro confere o acerto demissional e as guias antes de pagar. NÃO VERIFICADO quais destes o DP V3 já tem.

### C2-16 · MELHORIA · Prioridade, status e classificação das tarefas: três versões diferentes
- **Onde entra:** ficha do Task Gifts V2 (Parte 6 §5), Parte 5.11 e glossário.
- **O que os documentos dizem:**
  - `...\Gestão de Tarefas - Cadastros - Modelos\00 - Classificação de Tarefas.xlsx` usa a matriz de Eisenhower:
    - urgente e importante: fazer já, "Alta prioridade – urgente", vermelho;
    - importante e não urgente: agendar, "Importante", laranja;
    - urgente e não importante: delegar, "Média prioridade", verde;
    - nem urgente nem importante: eliminar.
  - `Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de Prioridade de Tarefas.xlsx` usa 5 níveis com outras cores, e `Cadastro Status de Tarefas.xlsx` tem 10 status.
  - O Task Gifts usa prioridade baixa, média, alta e crítica, e status pendente, no prazo, atrasado, recusado e retrabalho (dossiê).
  - `00 - Meios - Execução de Tarefas.xlsx` lista os meios: telefonar, e-mail, WhatsApp e pessoalmente.
- **Texto para colar (ficha do Task Gifts, "Regras do dono"):**
  > **Classificação de tarefa (desenho do dono):** usa a matriz de Eisenhower.
  > - Urgente e importante: fazer já (vermelho).
  > - Importante e não urgente: agendar (laranja).
  > - Urgente e não importante: delegar (verde).
  > - Nenhum dos dois: descartar.
  >
  > Toda tarefa registra o meio de execução (telefone, e-mail, WhatsApp, pessoalmente) e segue a régua de prazos da Parte 5.11. **A unificar:** o servidor tem duas listas de prioridade e de status (Vision360 e Projeto 2026) diferentes da do Task Gifts. O dono escolhe uma só, e o Task Gifts passa a usá-la.

### C2-17 · MELHORIA · Termos para o glossário
- **Onde entra:** GLOSSÁRIO.
- **O que os documentos dizem:**
  - `Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Vocabulário - Glossário - Empresa\Vocabulário - São Paulo.xlsx` traz termos da operação de SP: Repescagem, Seladora, Shrink, Plástico PP, Gramatura, Caixa P/M/G/GG, Caixa plástica P/M/G, Lacrar, Etiquetar.
  - `Vocabulário - Glossário - Empresa.xlsx` traz Matriz de Referência (Peça Piloto), Peça de Acerto de Máquina (Descartável), Colorista, Mold Label, Ezcad, LightBurn e DQP ("Duvidar, Questionar, Perguntar").
  - `...\00 - Glossário - Vocabulario - Tarefas.xlsx` define Controlar ("acompanhar de perto na fase inicial da delegação, até se estabelecer confiança"), Delegar ("definir o responsável, comunicar as responsabilidades e as expectativas de qualidade e tempo"), Negociar prazo e Negociar valor.
  - Quase todos esses termos estão sem significado na fonte.
- **Texto para colar (GLOSSÁRIO, linhas novas; os significados marcados "a confirmar" foram escritos pelo redator):**
  > | **Peça de acerto de máquina** | Peça usada para regular a máquina antes da gravação; é descartada e não conta como peça piloto (a confirmar) |
  > | **Matriz de referência** | A peça piloto aprovada, guardada como padrão do lote |
  > | **Repescagem** | Peças reprovadas na conferência que voltam para nova tentativa de gravação ou acabamento (a confirmar) |
  > | **Shrink / seladora** | Embalagem com filme plástico encolhido por calor / máquina que fecha o saco plástico |
  > | **Caixa P, M, G, GG** | Tamanhos-padrão das caixas de envio da Promo, personalizadas com a marca |
  > | **Ezcad / LightBurn** | Programas que comandam as máquinas de gravação a laser |
  > | **Colorista** | Quem acerta a cor da tinta conforme o padrão da marca do cliente (a confirmar) |
  > | **Mold label** | Etiqueta moldada (emborrachada ou injetada) aplicada no produto (a confirmar) |
  > | **DQP** | "Duvidar, questionar, perguntar": postura pedida antes de executar uma tarefa |
  > | **Controlar (tarefa)** | Acompanhar de perto quem recebeu a tarefa até haver confiança no trabalho |

### C2-18 · LACUNA · Marketing existia dentro de Artes
- **Onde entra:** Parte 4.15 (linha Marketing: "sem pessoa identificada") e Parte 4.4.
- **O que os documentos dizem:**
  - `Tarefas - Heloíza - Artes.xlsx` (Artes) tem como rotina:
    - agendar posts nas redes com antecedência;
    - calendário de campanhas (datas comemorativas);
    - status do WhatsApp e stories diários com fotos de produtos já personalizados;
    - mockups bonitos das fotos dos fornecedores;
    - "padrões de mockups para aprovação de artes, acelerando o processo";
    - baixar fotos dos fornecedores a cada trimestre.
  - `Tarefas - Matheus - Artes.xlsx` acrescenta: customizar catálogos Spot, Asia e Rampinelli com a marca Promo; criar pastas de logomarca pura e trabalhada de cada cliente.
  - O Visionário pede catálogos por ramo (Pet, Agro), catálogo de inverno e de verão e vídeos institucionais por ramo (Sicoob, Sicredi, Cresol).
- **Texto para colar (Parte 4.15, linha Marketing):**
  > **Histórico (2023–24):** o marketing era feito por Artes: calendário de campanhas, posts e status diários com fotos de pedidos já gravados, catálogos de fornecedores com a marca Promo e catálogos por ramo de cliente. **Pendente do dono:** quem faz isso hoje e se o Promo Design V2 ganha uma fila "Marketing" para essas peças. Padrões de mockup para aprovação rápida entram no Design (P08).

### C2-19 · LACUNA · Ritos de gestão (reuniões, lista semanal, 1:1, treinamento)
- **Onde entra:** Parte 5 (seção nova "Ritos de gestão") e Parte 4.1, que já tem a reunião das 08:20.
- **O que os documentos dizem:**
  - `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`, aba "Rotina Diária":
    - "Criar todo domingo a lista de tarefas semanais para cada colaborador";
    - "Reunir aos sábados com os líderes, alinhamento de expectativas".
  - Na aba "Tarefas Gerais":
    - reunião diária de alinhamento de cada coordenador de setor em SP;
    - 1:1 semanal com os líderes e mensal com a equipe;
    - calendário de feedback;
    - agenda de treinamento aos sábados, cada semana um setor;
    - apostilas, treinamentos e provas por função;
    - checklist e POP para cada tarefa e função.
  - `Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Reuniões\Gestão de Reuniões.docx` (texto de terceiro) descreve 7 tipos de reunião e um modelo de ata.
- **Texto para colar (Parte 5, seção nova):**
  > **Ritos de gestão (desenho do dono).**
  > - **Diário:** 08:20, reunião da diretoria; 08:30–09:12, conversas de 5 min entre vendedor e coordenadores (já na Parte 4.1). Em SP, cada coordenador faz o alinhamento diário do seu setor.
  > - **Semanal:** o gestor monta a lista de tarefas da semana de cada colaborador (no Task Gifts); 1:1 com cada líder.
  > - **Mensal:** 1:1 com cada colaborador.
  > - **Calendário de feedback e de treinamentos:** um setor por vez.
  > - **POP e checklist:** cada tarefa e função tem os seus; a prova de conhecimento por função fica no Multiplixe.
  >
  > **[A CONSTRUIR]** (NÃO VERIFICADO se Task Gifts ou DP V3 agendam 1:1).

### C2-20 · LACUNA (pergunta ao dono) · Premiação e remuneração variável
- **Onde entra:** DD-32 (percentuais de comissão), ficha do Task Gifts (gamificação), DP V3 e Parte 5.2.
- **O que os documentos dizem:**
  - O Visionário pede:
    - processo de premiação do Comercial por prospecção de clientes novos, ativação e margem de lucro;
    - "bônus como campanha mensal";
    - moeda e troféu por venda no mês e no ano;
    - **concurso de avaliações no Google Meu Negócio** entre vendedores, com o pedido de avaliação feito depois de um pós-venda bem-sucedido;
    - modelo de PLR e "verificar como pagar o bônus dos vendedores dentro da lei (CLT)";
    - presentes de fim de ano por cargo e meritocracia;
    - presente na volta das férias e no aniversário;
    - cartão de premiação.
  - `Tarefas - Abner - Tecnologia 2.xlsx` pede um "painel de vendas do mês por vendedor e geral, premiações e metas".
  - No manual: PLR 0 ocorrências; Google Meu Negócio só no Promo Lux (RN-27).
- **Texto para colar (Parte 10.2, complemento da DD-32):**
  > Além dos percentuais de comissão, o dono desenhou (2023–24) uma **premiação variável** do Comercial: prospecção, ativação, margem, campanha do mês, troféu e avaliações conquistadas no Google. Também previu PLR e bônus dentro da CLT. **Decidir:** se a premiação existe, quais critérios, onde é calculada (Champions mede, Task Gifts mostra pontos, DP V3 paga na folha) e o enquadramento legal (PLR ou prêmio).

### C2-21 · MELHORIA · Presente do comprador: definição anual e controle do estoque de presentes
- **Onde entra:** Parte 5.12.
- **O que os documentos dizem:**
  - `00 - Tarefas - Joaquim - Visionário 2.xlsx` pede "Definir presentes para clientes 2023". A versão Atualizado 2 pede "plano para definir os presentes anuais" e "processo de controle do estoque de presentes em SP contra desvio".
  - `Tarefas - Abner - Tecnologia 2.xlsx` pede o registro, no CRM, dos presentes enviados ao cliente, com aviso ao vendedor da quantidade e do presente enviado.
  - `Tarefas - Ana - Coordenação SP.xlsx` (coordenação SP) pede "levantar a quantidade de presentes disponíveis para clientes".
- **Texto para colar (Parte 5.12, itens novos):**
  > - **Todo ano** o dono define a lista de presentes do ano por faixa de valor de pedido.
  > - O **estoque de presentes** em SP é controlado como estoque próprio no Estoki (entrada, saída por pedido, inventário), para evitar desvio.
  > - Cada presente enviado é registrado no pedido (Champions) e o vendedor é avisado.

### C2-22 · LACUNA · Proteção da marca e do projeto junto ao fornecedor e à gravadora
- **Onde entra:** P20 (O.S.), P22 (ordem de compra), P24 (produção no fornecedor) e P32b (gravação externa); Partes 4.5 e 4.6.
- **O que o documento diz:** `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` pede:
  - colocar no fechamento de arquivo o texto "**Expressamente proibido colocar a logomarca do fornecedor**";
  - proibir o fornecedor ou a gravadora de postar o projeto;
  - "criar contrato que será enviado junto com a O.S. de fabricação (bonés, botinas, coolers e demais itens personalizados pelo fabricante)";
  - conferir a mercadoria na importadora antes de personalizar;
  - bloquear as gravadoras de ver o catálogo e o status do WhatsApp de SP. Este último vem de `Tarefas - Abner - Tecnologia 2.xlsx`.
- **Texto para colar (Parte 4.6, "Regras do dono"):**
  > **Toda O.S. e ordem de compra enviada a fabricante ou gravadora** leva as condições padrão: proibido pôr a marca do fornecedor no produto; proibido divulgar o projeto ou a marca do cliente; especificação, quantidade, prazo e o que acontece em caso de defeito ou atraso (contrato anexo para itens fabricados sob encomenda: bonés, calçados, coolers). Antes de mandar personalizar, Compras confere a mercadoria na importadora. **[A CONSTRUIR]** no Supply (texto padrão da OCF) e no Design (rodapé da O.S.).

### C2-23 · MELHORIA · Condições comerciais da Spot (prazo e corte de horário)
- **Onde entra:** ficha de fornecedor no Promo Supply V2 e no Gifts (prazos); P21, P24 e P26.
- **O que os documentos dizem:** `Bitrix24\Vision360\APIs\API Fornecedores\Spot\...`:
  - `spot_condicoes_comerciais2024_25`: a tabela de preço não inclui a gravação; o desconto de revenda é de 45%; não há quantidade mínima;
  - produto sem gravação sai no dia útil seguinte na Grande SP, com pedido até as 16h;
  - `spot_prazos_personalizacoes2024_25`: a gravação leva de 48 h a 10 dias conforme a quantidade, contados **depois da aprovação da arte**; o serviço de 48 h exige pedido até as 15h.
- **Texto para colar (ficha do Supply, "Regras por fornecedor"):**
  > **Spot (condições 2024–25):** preço de tabela sem gravação; desconto de revenda de 45%; sem mínimo. Produto liso: pedido até 16h sai no dia útil seguinte (Grande SP). Gravação pela Spot: de 48 h a 10 dias conforme a quantidade, contados da aprovação da arte; 48 h só com pedido até 15h. O Supply deve guardar esses prazos e horários de corte por fornecedor e usá-los na data prevista do P24. As condições devem ser revistas a cada catálogo anual.

### C2-24 · MELHORIA (alerta) · "Centro de Custos.docx" não é o plano de contas da Promo
- **Onde entra:** Parte 4.14 e ficha do Promo Finance V2.
- **O que o documento diz:** `...\44 - Material a Processar\10 - Material a Processar\Centro de Custos.docx` é um plano de centros de custo genérico de empresa de comunicação visual (banners, letra-caixa), sem relação com brindes.
- **Texto para colar (Parte 4.14, nota):**
  > O documento "Centro de Custos" do servidor é um modelo genérico de comunicação visual, não da Promo. O plano de contas e os centros de custo da Promo (por polo RV/SP e por departamento) ainda precisam ser definidos no Finance. Não usar esse modelo como base.

### C2-25 · LACUNA · Integrações previstas que o manual não lista
- **Onde entra:** Parte 7 §2 (Integrações externas) e DD-08.
- **O que o documento diz:** `Bitrix24\Vision360\APIs\Listagem  - APIS - Selecionadas - Integrar.xlsx`:
  - Receita (CNPJ);
  - **Sintegra (inscrição estadual)**;
  - **IBGE**;
  - XBZ, Asia, Spot e Só Marcas ("mudar BD para Supabase");
  - ERA e Pontual (integrar);
  - Sonax (VoIP) e WaVoip (criar);
  - Lalamove;
  - Bling com 3 CNPJs (coerente com plano-D18);
  - Gmail, Evolution e Google Workspace/Drive;
  - **Power BI** (painéis de Comercial, Financeiro, Logística, Gravação e Manuseio);
  - Rodonaves e Braspress;
  - **Elephant Drive** (backup).
  - O grep no manual acha 0 ocorrências de Sintegra, IBGE, Power BI e Elephant.
- **Texto para colar (Parte 7 §2, linhas novas):**
  > | Singu / Finance | **Sintegra** | Validar a inscrição estadual do cliente (NF correta, regra de ICMS) | [A CONSTRUIR] |
  > | Singu / Loggi | **IBGE** | Código e nome oficial de município (endereços e cobertura de transportadora) | NÃO VERIFICADO |
  > | Supply / Gifts | **ERA Import, Pontual/União Brindes** | Catálogo e pedido como os demais fornecedores com API | [A CONSTRUIR] |
  > | Painel da diretoria | **Power BI** (ideia de 2025) | Painéis por área; a DD-08 decide se o painel fica no Champions ou em BI externo | Pendente DD-08 |
  > | Infra | **Elephant Drive** | Backup em nuvem do servidor de arquivos | NÃO VERIFICADO |

### C2-26 · DIVERGÊNCIA HISTÓRICA · Papel das ferramentas no Vision360 (Bitrix no centro) e "Bitrix24 e Compras"
- **Onde entra:** Parte 8 (Bitrix24: quem herda cada peça) e Parte 6 §8 (descontinuados).
- **O que os documentos dizem:**
  - `Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bitrix24.docx` põe o Bitrix como plataforma central: CRM, tarefas, chat, chamadas e vídeo, emissão de pedido, calendário, fluxos, controle de horas, telefonia externa, RH/DP (feed, relógio de ponto, medalhas), metas/KPI e marketing por e-mail, WhatsApp e SMS.
  - `Keenthemes.docx`: tela de pedidos e orçamentos para os vendedores.
  - Os outros **24 arquivos** são cópias em branco do modelo do WhatsApp ("principal ferramenta de comunicação... Integração: Evolution API"): Activepieces, Bizagi, Bling, Bubble, Dify, Flowise, Grafana, Groq, Lalamove, Lusha, Mautic, N8N, Nocodb, Odoo, OneSignal, OpenAI, Portho Theme, Power BI, Sonax, Supabase, Typebot, WaVoip e as APIs da Receita.
  - `...\44 - Material a Processar\10 - Material a Processar\Bitrix24 e Compras.docx`: o Bitrix seria a base de clientes, produtos e pedidos, integrado ao Bling para NF. Sequência depois da venda: 01 fechamento da O.S.; 02.A compra de produto pronto; 02.B fabricação terceirizada, que já chega personalizada. Essa sequência coincide com os "grupos de produção" do glossário.
- **Texto para colar (Parte 8, nota no início):**
  > **Histórico:** em 2024–25 o dono descreveu o Bitrix24 como plataforma central de tudo: CRM, tarefas, chat, telefonia, ponto, metas, marketing e base de clientes, produtos e pedidos com NF pelo Bling (`Vision360\Papel de Cada Ferramenta\Bitrix24.docx`; `44 - Material a Processar\Bitrix24 e Compras.docx`). Isso foi substituído pela arquitetura de 25/11/2026: cada função tem hoje um sistema dono (Parte 2) e o Bitrix sai. A sequência de 2024, "O.S. → compra de produto pronto ou fabricação terceirizada já personalizada", continua válida e corresponde aos grupos de produção. Os arquivos "Papel de cada ferramenta" das outras ferramentas nunca foram preenchidos.

### C2-27 · DIVERGÊNCIA HISTÓRICA · "Proibido usar o WhatsApp para fazer ligações"
- **Onde entra:** ficha do Zapp Web V2 (voz e WaVoip) e Parte 5.10.
- **O que o documento diz:** `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` diz "Proibido usar o WhatsApp para fazer ligações". O mesmo período previa Sonax e Microsip (VoIP) para telefonia. O manual cita WaVoip 6 vezes e prevê voz pelo Zapp.
- **Texto para colar (ficha do Zapp, "Regras do dono"):**
  > Em 2023–24 a regra era "proibido ligar pelo WhatsApp" (a telefonia era VoIP, Sonax/Microsip). Com as ligações dentro do Zapp Web V2 (gravadas e ligadas ao cliente), a regra passa a ser "ligar só pelo Zapp, nunca pelo WhatsApp do celular". **Confirmar com o dono.**

### C2-28 · MELHORIA · Ferramentas antigas citadas nas rotinas e quem herda cada uma
- **Onde entra:** Parte 6 §8 (descontinuados) e Parte 8.2 (de → para).
- **O que os documentos dizem:** as rotinas de 2023–24 em `44 - Material a Processar\Tarefas e Metas\` usam:
  - Polichat, Whaticket e ZapWeb (WhatsApp);
  - Sonax e Microsip (VoIP);
  - Leads2B e LinkedIn Sales Navigator (prospecção);
  - Mailtrack (rastreio de e-mail);
  - Asana (tarefas);
  - planilhas de orçamentos, vendas, boletos, vales e fretes;
  - catálogo do WhatsApp.
  - No manual, Polichat, Whaticket, Leads2B, Mailtrack e Asana têm 0 ocorrências.
- **Texto para colar (Parte 8.2, linhas novas):**
  > | Polichat, Whaticket, ZapWeb | Zapp Web V2 |
  > | Sonax, Microsip (VoIP) | Voz no Zapp Web V2 (WaVoip), C2-27 |
  > | Leads2B, LinkedIn Sales Navigator | Promo Lux (ICP) e Champions (`/sdr`) |
  > | Mailtrack | Fuxico ou Sales Machine/Champions (DD-15) |
  > | Asana, listas em Excel por pessoa | Task Gifts |
  > | Planilhas de vendas, boletos, vales e fretes a pagar | Champions, Finance, DP V3, Loggi |

### C2-29 · MELHORIA · SDR e Inteligência Comercial: o que a rotina de 2023 acrescenta
- **Onde entra:** Partes 4.1, 4.2 e 5.2; P01–P04.
- **O que os documentos dizem:**
  - `Tarefas - Dany - Prospecção Ativa.xlsx`, função "Captação de Clientes | Assistente Comercial (SDR)":
    - primeiro contato com leads qualificados pela Análise Comercial;
    - prospecção ativa por telefone;
    - e-mail com apresentação e **catálogo específico do nicho**;
    - registrar no CRM o nome, perfil, telefone, WhatsApp e e-mail do comprador e a data da prospecção;
    - **descobrir o decisor de compra de brindes** (Marketing, Compras ou RH);
    - passar o lead aquecido ao vendedor.
  - `Tarefas - Emy` e `Tarefas - Gabriel - Prospecção Inteligência.xlsx`: qualificar leads pelo ICP; abastecer o funil dos vendedores; trabalhar no Bitrix, no Leads2B e no Excel; baixar e catalogar fotos dos fornecedores a cada trimestre.
- **Texto para colar (Parte 4.2, SDR, item novo):**
  > **Passos do SDR (rotina 2023):** recebe o lead já qualificado pela Inteligência; liga; identifica o decisor da compra de brindes (Marketing, Compras ou RH); envia a apresentação e o catálogo do nicho; registra os dados do comprador no Singu/Champions; entrega ao closer só o lead aquecido.

### C2-30 · MELHORIA · Uniformes por cor e setor em SP
- **Onde entra:** Partes 4.8–4.12 (setores de SP) e ficha do Visão V2 (identificar o setor pela câmera).
- **O que o documento diz:** `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`: "Trabalhar com 4 cores de uniforme para São Paulo: verde 01 para Manuseio, azul-marinho para Expedição, verde 02 para Gravação (Fast) e roxo para Triagem".
- **Texto para colar (Parte 4, introdução dos setores de SP):**
  > **Uniforme por setor em SP (desenho do dono):** Manuseio verde 1, Expedição azul-marinho, Gravação (Fast) verde 2, Triagem roxo. A cor ajuda a ver pela câmera (Visão V2) quem está fora do seu setor. Confirmar se está em uso.

### C2-31 · Alerta de segurança · Segredos em arquivos do servidor
- **Onde entra:** Parte 9.6 (riscos e alertas).
- **O que foi achado:** há segredo em `Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ASIA.txt`, em `Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\Spot.txt` e em `Bitrix24\Vision360\APIs\API Fornecedores\XBZ\XBZ.txt`. O conteúdo não foi copiado.
- **Texto para colar (Parte 9.6):**
  > Três arquivos de texto da pasta `Bitrix24\Vision360\APIs\API Fornecedores` (Asia, Spot, XBZ) guardam credenciais de acesso às APIs dos fornecedores numa pasta compartilhada do servidor. Mover para o cofre de segredos dos sistemas e trocar as credenciais; a pasta fica só com a documentação.

### C2-32 · MELHORIA · Ideias do dono (não decididas) para "Propostas herdadas"
- **Onde entra:** Parte 10.4. São ideias da lista de tarefas do dono de 2023–24, não decisões.
- **O que o documento diz:** `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` (e versões 2 e sem número):
  - cargo de **Suporte/Sucesso do Cliente** para o pós-venda;
  - subdepartamentos do Comercial para **Feiras e Eventos** e para **Licitações**;
  - Departamento de Controladoria e Produtividade (já existe como "Auditoria, Gestão de Produtividade e Patrimônio");
  - **sensores de contagem** nas esteiras UV, nas máquinas de serigrafia e laser e numa esteira de manuseio de itens pequenos;
  - marcador laser em cruz em todos os berços e prensas;
  - **painel por hora** do resultado de cada pessoa em SP;
  - lâmpada com botão no Manuseio para chamar o coordenador sem barulho;
  - aplicativo de treinamento "tipo Jogo do Milhão" e de teste de recrutamento;
  - catálogo genérico de grandes marcas a partir do catálogo Sicoob;
  - kits de onboarding em caixas-padrão;
  - agenda bimestral de manutenção das máquinas;
  - mapeamento de todos os processos com o analista de processos.
  - Linhas de teor pessoal ou sensível do mesmo arquivo não foram aproveitadas.
- **Texto para colar (Parte 10.4, linhas novas):**
  > | Ideia do dono (2023–24) | Sistema que receberia | Situação |
  > |---|---|---|
  > | Sucesso do Cliente (cargo de pós-venda) | Champions (P42) | Não decidido |
  > | Subdepartamentos Feiras e Eventos e Licitações | Champions | Não decidido |
  > | Contagem automática de peças por sensor nas máquinas e esteiras | Fast V2 (produtividade e apontamento) | Não decidido |
  > | Painel de produtividade de SP atualizado por hora | Fast/Estoki → painel da diretoria (DD-08) | Não decidido |
  > | Chamada silenciosa do coordenador no Manuseio | Fast V2 | Não decidido |
  > | Treinamento e recrutamento em formato de jogo | Multiplixe / DP V3 | Não decidido |
  > | Manutenção bimestral de todas as máquinas | Fast V2 (TPM) | Parcial (TPM cobre gravação) |

---

## 3. Lista completa dos arquivos da fatia (prova de cobertura)

Legenda: "lido integralmente" = o texto inteiro foi lido. "Lido por estrutura" = título, sumário e páginas iniciais; é material de terceiro ou de API e o motivo está na linha. "Não relido — já citado" = o manual já usa o arquivo, conferido por grep. "Excluído" = não aberto, com o motivo.

### 3.1 Arquivos únicos (370)

| Nº | Caminho no servidor (a partir de `40 - SISTEMAS\`) | Situação |
|---|---|---|
| 001 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\712353468-Organograma-Acelerador-Empresarial.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 002 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\728031007-Proposta-Qulture-rocks-RECONLOG.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 003 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Acelerador Empresarial\Ebook Marcus Marques_V4.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 004 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Acelerador Empresarial\mapa-acelerador-empresarial.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 005 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Acelerador Empresarial\O_Verdadeiro_Poder_Vicente_Falconi.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 006 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Alinhamento de Expectativas - Reunião - Feedbacks\690326457-G4-E-book-O-Guia-Definitivo-do-Feedback.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 007 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Avaliação de Desempenho\627557742-Tudo-sobre-Avaliacao-de-Desempenho-90-180.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 008 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\499612000-10-Habitos-Para-Uma-Comunicacao-Assertiva.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 009 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\741924621-E-book-Comunicacao-eficiente.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 010 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\Comunicacao Nao-Violenta - Marshall B. Rosenberg.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 011 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\COMUNICACAO-ASSERTIVA-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 012 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\COMUNICACAO_ASSERTIVA.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 013 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\Comunicação Assertiva Aprenda a Arte de falar e influenciar - Dédora Brum PC.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 014 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Comunicação Assertiva\Ebook-Alicerce-Flávio-6.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 015 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\553042394-05-EAG-Empresa-Autogerenciavel.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 016 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\583050795-Cultura-Organizacional-Tendencias-2021-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 017 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\647313259-Gente-e-Cultura-4-0.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 018 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\704111507-Cultura-Encontro-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 019 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\704111532-Cultura.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 020 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\709593705-Roteiro-perguntas-para-Fit-Cultural.xlsx | lido integralmente |
| 021 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\742548699-Avaliacao-fit-cultural.xlsx | lido integralmente |
| 022 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\751045689-Cultura-organizacional-guia-completo-com-exemplos-e-boas-pra-ticas.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 023 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\844948266-guia-passo-a-passo-planejamento-estrategico-atualizado.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 024 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\desenvolvimento_das_diretrizes_da_cultura.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 025 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Delegação de Tarefas\528641909-delegar-tarefas.pdf | não legível (PDF protegido por senha/criptografia) — classificado pelo nome: livro/e-book de terceiro sobre delegação |
| 026 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Delegação de Tarefas\602629864-Modelo-de-Delegacao.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 027 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Delegação de Tarefas\750974563-Ebook-Delegacao-e-motivacao.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 028 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Delegação de Tarefas\E-book-Gestao-de-Tarefas-v02b-24-11-2023.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 029 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Delegação de Tarefas\O poder de delegar.docx | lido integralmente |
| 030 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Demissão\738058352-Oficial-Guia-Pra-tico-da-Demissa-o.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 031 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Descrição de Cargos\616419355-02-Modelo-Descricao-de-Cargos-Em-Exel.xlsx | lido integralmente |
| 032 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Descrição de Cargos\620327912-e-Book-Modelos-de-Descricao-de-Cargos-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 033 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Descrição de Cargos\622047434-manual-de-descricao-de-cargos-2.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 034 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\313021884-Mapeamento-de-Processos.xls | lido integralmente |
| 035 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\376204658-eBook-Scrum-e-Metodos-Ageis.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 036 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\408870747-17-ferramentas-Lean.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 037 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\421656173-Gestao-de-Processos.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 038 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\447259167-Guia-de-bolso-Lean-Seis-Sigma.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 039 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 040 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\654271536-Indicadores-de-Desempenho.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 041 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\a-startup-enxuta-eric-ries-livro-completo.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 042 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\Gestão de Alta Performance - Andrew S. Grove.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 043 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\Gestão de Alta Performance PDF.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 044 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\Guia-de-Metologias-Ageis.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 045 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\Scrum - A arte de fazer o dobro do trabalho na metade do tempo - Jeff Shuterland.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 046 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\Kanban\504585383-Apostila-Kanban-Certiprof.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 047 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 048 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\371530757-GPD-FALCONI.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 049 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 050 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 051 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 052 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf | não legível (PDF protegido) — classificado pelo nome: guia ABPMP CBOK (terceiro) |
| 053 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf | não legível (PDF protegido) — classificado pelo nome: guia ABPMP CBOK, 2ª cópia (terceiro) |
| 054 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\BPMN2_0_Poster_PT.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 055 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx | lido integralmente |
| 056 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx | lido integralmente |
| 057 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 058 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 059 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\E-book_-_Manual_de_gestão_por_processos.pdf | não legível (PDF protegido) — classificado pelo nome: e-book de gestão por processos (terceiro) |
| 060 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\gestao_por_processos_fnq.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 061 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\guia-pratico-de-gestao-de-processos-v1-maio-de-2024.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 062 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\iProcess-Guia-de-referencia-BPMN2_v20140124.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 063 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\POP-0001-ANEXO-A-Guia-simplificado-de-boas-praticas-em-modelagem.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 064 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Programas de Gestão de Processos.xlsx | lido integralmente |
| 065 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Treinamento BPMN 2.0 VP Consulting.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 066 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Reuniões\Gestão de Reuniões.docx | lido integralmente |
| 067 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Growth\503450924-E-book-Growth-V4.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 068 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Growth\692529697-Livro-G4-Fundamentos-Em-Growth.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 069 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Growth\711438476-Growth-Map-G4-Educacao.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 070 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Growth\722087324-Script-de-Ligacao-Growth-Machine.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 071 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Liderança\712077138-Seja-o-Lider-Que-Todos-Querem-Ouvir-Ricardo-Costa-v-Silva.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 072 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Liderança\721180269-04-LIDERANCA-E-GESTAO-DE-PESSOAS-HENRI-G4-TRACTION.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 073 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Liderança\741924044-LID-E-book-Perfis-e-competencias-de-um-a-lider.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 074 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Liderança\741927511-LID-Gestao-de-mudanca.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 075 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Liderança\743221717-02-EAG-Guia-Definitivo-11.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 076 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Marketing\832254775-Marketing-6-0-Philip-Kotler.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 077 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Matriz de Eisenhower\Matriz de Eisenhower.docx | lido integralmente |
| 078 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\638135760-OKR-Objetivos-e-Resultados-Chave.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 079 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\684940489-OKR-Guia-na-pratica-G4-Educacao.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 080 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\700115333-EAG-Metas-SMART.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 081 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\712579687-OKR-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 082 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\717054308-Ebook-Metas-e-Resultados.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 083 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\718985865-71-Exemplos-de-OKR-para-inspirar-suas-metas-Blog-CoBlue.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 084 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\PDI - Plano de Desenvolvimento Individual\631759034-e-book-pdi-plano-de-desenvolvimento-individual-1.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 086 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Perfil Comportamental - Gestão por Competências\467412031-Apostila-de-desenvolvimento-de-competencias-Atualizada.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 087 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Perfil Comportamental - Gestão por Competências\534400907-Entrevista-por-competencia.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 088 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Perfil Comportamental - Gestão por Competências\722271598-O-que-e-perfil-comportamental.docx | lido integralmente |
| 089 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Pesquisa - Clima Organizacional\552583079-Kit-de-Ferramentas-do-RH-Cleia-Elaine-Soares.doc | não legível (.doc antigo, texto embaralhado na conversão) — classificado pelo nome: kit de ferramentas de RH de terceiro |
| 090 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Planejamento Estratégico\Planejamento 4.0.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 091 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Plano de Cargos e Salários\520990345-40941270-Planos-de-Carreira.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 092 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Plano de Cargos e Salários\726917428-1-E-book-Passo-a-Passo-Do-Processo-de-Implantacao-Cargos-e-Salarios-RH-Humanizado.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 093 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\SLA\Links.docx | lido integralmente |
| 094 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\SLA\SLA.docx | lido integralmente |
| 095 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\577867997-LIVRO-G4-Fundamentos-em-Experiencia-do-Cliente.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 096 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\609399601-framework-uau.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 097 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\609399603-jornada-marcante.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 098 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\609399604-quem-e-o-seu-cliente.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 099 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\609399759-Customer-Experience.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 100 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\609400143-Cx-e-Atitude.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 101 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\697980717-CADERNO-DE-ESTUDOS-FORMACAO-DE-ATENDIMENTO-E-EXPERIENCIA-DO-CLIENTE.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 102 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\837384581-Obsessao-pelo-cliente-Working-Colin-Bryar-Bill-Carr.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 103 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\A Arte de Encantar Clientes - Erik Penna.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 104 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\Como Fazer Amigos _ Influenciar Pessoas.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 105 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\Customer Success_ O Sucesso das Empresas Focadas em Clientes - Hiram B. Damin.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 106 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\O-jeito-disney-de-encantar-os-clientes-1-ediao-pr_e3c327d85f68778190b23906f6044129.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 107 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\pdfcoffee.com_e-book-implantando-cs-v2-pdf-free.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 108 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Sucesso do Cliente - Customer Success - CX\Satisfacao-Garantida-Tony-Hsieh.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 109 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Vocabulário - Glossário - Empresa\647759813-Dicionario-de-Competencias-Comportamentais.docx | lido integralmente |
| 110 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Vocabulário - Glossário - Empresa\Vocabulário - Glossário - Empresa.xlsx | lido integralmente |
| 111 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Vocabulário - Glossário - Empresa\Vocabulário - São Paulo.xlsx | lido integralmente |
| 112 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Analista de Departamento Pessoal.pdf | lido integralmente |
| 113 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Analista de Recursos Humanos.pdf | lido integralmente |
| 114 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\AP23-Ramos-da-Administracao-web-1.pdf | lido por estrutura — guia do CFA sobre ramos da Administração (terceiro, 64 p.) |
| 115 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Assistente de Departamento Pessoal.pdf | lido integralmente |
| 116 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Biltech.pdf | lido integralmente |
| 117 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Colaboradores - Rio Verde.xlsx | lido integralmente — só nome, cargo e polo aproveitados; coluna de salário vazia |
| 118 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Colaboradores - São Paulo.xlsx | lido integralmente — só nome, cargo e polo aproveitados; coluna de salário vazia |
| 119 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\MR014583_20242024_03_22T17_41_56.pdf | lido integralmente |
| 120 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Relação - Cargos e Salários.xlsx | lido integralmente — coluna SALÁRIO vazia; só cargos aproveitados |
| 121 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Assistente - Compras\Assistente de Compras.docx | lido integralmente |
| 122 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\CBO 354210 – Supervisor de compras - Descrição do Cargo.pdf | lido integralmente |
| 123 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\CBO 354210 – Supervisor de compras - Descrição do Cargo2.pdf | lido integralmente |
| 124 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\CBO 354210 – Supervisor de compras - Descrição do Cargo3.pdf | lido integralmente |
| 125 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\CBO 354210 – Supervisor de compras - Descrição do Cargo4.pdf | lido integralmente |
| 126 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\Coordenador de Compras.docx | lido integralmente |
| 127 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Coordenador - Compras\O Que Faz um Supervisor de Compras.docx | lido integralmente |
| 128 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Organograma - Promo Brindes\Listagem de Colaboradores.xlsx | lido integralmente — tem coluna de sexo; só nome e polo aproveitados |
| 129 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Organograma - Promo Brindes\Organograma - Promo Brindes - Rio Verde.xlsx | lido integralmente |
| 130 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Organograma - Promo Brindes\Organograma - Promo Brindes - São Paulo.xlsx | lido integralmente |
| 131 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Organograma - Promo Brindes\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx | lido integralmente |
| 132 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Organograma - Promo Brindes\Time Promo Brindes - 2M.xlsx | lido integralmente |
| 133 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Artes.xlsx | lido integralmente |
| 134 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Comercial.xlsx | lido integralmente |
| 135 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Compras - 2026.xlsx | lido integralmente |
| 136 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Departamento Pessoal.xlsx | lido integralmente |
| 137 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Estoque e Triagem.xlsx | lido integralmente |
| 138 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Expedição e Logística.xlsx | lido integralmente |
| 139 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Financeiro - 2026.xlsx | lido integralmente |
| 140 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Gravação.xlsx | lido integralmente |
| 141 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Importação.xlsx | lido integralmente |
| 142 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Manuseio e Embalagem.xlsx | lido integralmente |
| 143 | Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Recursos Humanos.xlsx | lido integralmente |
| 144 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Activepieces.docx | lido integralmente |
| 145 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\API - Receita (2).docx | lido integralmente |
| 146 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\API - Receita (3).docx | lido integralmente |
| 147 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Banco de Dados Receita - API.docx | lido integralmente |
| 148 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bitrix24.docx | lido integralmente |
| 149 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bizagi.docx | lido integralmente |
| 150 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bling.docx | lido integralmente |
| 151 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bubble.docx | lido integralmente |
| 152 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Dify.docx | lido integralmente |
| 153 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Flowise.docx | lido integralmente |
| 154 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Grafana.docx | lido integralmente |
| 155 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Groq.docx | lido integralmente |
| 156 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Keenthemes.docx | lido integralmente |
| 157 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Lalamove.docx | lido integralmente |
| 158 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Lusha.docx | lido integralmente |
| 159 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Mautic.docx | lido integralmente |
| 160 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\N8N.docx | lido integralmente |
| 161 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Nocodb.docx | lido integralmente |
| 162 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Odoo.docx | lido integralmente |
| 163 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\OneSignal.docx | lido integralmente |
| 164 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\OpenAI.docx | lido integralmente |
| 165 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Portho Theme.docx | lido integralmente |
| 166 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Powerbi.docx | lido integralmente |
| 167 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Sonax.docx | lido integralmente |
| 168 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Supabase.docx | lido integralmente |
| 169 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Typebot.docx | lido integralmente |
| 170 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\WaVoip.docx | lido integralmente |
| 171 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Gmail.docx | lido integralmente |
| 172 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Google Calendar.docx | lido integralmente |
| 173 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Google Contacts.docx | lido integralmente |
| 174 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Google Documentos - Google Docs.docx | lido integralmente |
| 175 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Google Drive.docx | lido integralmente |
| 176 | Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Google Workspace\Google Planilhas - Google Sheets.docx | lido integralmente |
| 177 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\00 - Nomenclatura de Tarefas.xlsx | lido integralmente |
| 178 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de de Tipos de Tarefas.xlsx | lido integralmente |
| 179 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de de Tipos Tarefas.xlsx | lido integralmente |
| 180 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de Prioridade de Tarefas.xlsx | lido integralmente |
| 181 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de Tarefas - Modelos - Padrão.xlsx | lido integralmente |
| 182 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro Status de Tarefas.xlsx | lido integralmente |
| 183 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Imperativo - Tarefas.docx | lido integralmente |
| 184 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Assunto de Tarefas.pdf | lido integralmente |
| 185 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Prioridade de Tarefas.pdf | lido integralmente |
| 186 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Status de Tarefas.pdf | lido integralmente |
| 187 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Tipos de Tarefa.pdf | lido integralmente |
| 188 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\TAREFAS A CONCLUIR.docx | lido integralmente |
| 189 | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Tarefas e Status - Ordem de Serviço.docx | lido integralmente |
| 190 | Bitrix24\Vision360\APIs\Listagem  - APIS - Selecionadas - Integrar.xlsx | lido integralmente |
| 191 | Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 192 | Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 193 | Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ASIA.txt | lido por estrutura — segredo em ASIA.txt (não copiado) |
| 194 | Bitrix24\Vision360\APIs\API Fornecedores\Banco de Dados - Receita Federal\Banco de Dados Receita Federeal - API.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 195 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CATEGORIAS_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 196 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CATEGORIAS_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 197 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CATEGORIAS_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 198 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CRUZADO_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 199 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CRUZADO_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 200 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_CRUZADO_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 201 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_GRAVACAO_COMPLETO_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 202 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_GRAVACAO_COMPLETO_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 203 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_GRAVACAO_COMPLETO_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 204 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_LOCAIS_GRAVACAO_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 205 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_LOCAIS_GRAVACAO_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 206 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\INVENTARIO_LOCAIS_GRAVACAO_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 207 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\API - Spot.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 208 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\Manual Webservices BR v1.0.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 209 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\Spot.txt | lido por estrutura — segredo em Spot.txt (não copiado) |
| 210 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\TechnicalDocumentation.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 211 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API - Documentação Completa\API_SPOT_STRICKER_DOCUMENTACAO_COMPLETA.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 212 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API - Documentação Completa\API_SPOT_STRICKER_DOCUMENTACAO_COMPLETA.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 213 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API - Documentação Completa\DOCUMENTACAO_COMPLETA_API_SPOT_STRICKER.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 214 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API - Documentação Completa\DOCUMENTACAO_COMPLETA_API_SPOT_STRICKER.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 215 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Cores de Produtos - Spot\INVENTARIO_CORES_SPOT_STRICKER.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 216 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Cores de Produtos - Spot\INVENTARIO_CORES_SPOT_STRICKER.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 217 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Cores de Produtos - Spot\INVENTARIO_CORES_SPOT_STRICKER.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 218 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\spot_condicoes_comerciais2024_25_1392677136672e28cb3e96b.pdf | lido integralmente (condições comerciais Spot 2024-25) |
| 219 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\spot_condicoes_condicoesgeraisvenda2024_25_56908125766e960c13ac1e (1).pdf | lido integralmente (condições gerais de venda Spot) |
| 220 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\spot_prazos_personalizacoes2024_25_1932859593672e28d98fd3d.pdf | lido integralmente (prazos de personalização Spot) |
| 221 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\Tabela+de+preço.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 222 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\Catálogos\Cat_OurNature_-_Spot_2024-25.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 223 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\Catálogos\Cat_Spot_2024-25.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 224 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Download - Site\Catálogos\Diaries_2025-spot.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 225 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Materiais - Produtos - Spot\INVENTARIO_MATERIAIS_SPOT_STRICKER.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 226 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Materiais - Produtos - Spot\INVENTARIO_MATERIAIS_SPOT_STRICKER.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 227 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Materiais - Produtos - Spot\INVENTARIO_MATERIAIS_SPOT_STRICKER.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 228 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\INVENTARIO_GRAVACAO_PRECOS_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 229 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\INVENTARIO_GRAVACAO_PRECOS_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 230 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\INVENTARIO_GRAVACAO_PRECOS_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 231 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\MEMORIAL_DESCRITIVO_TABELAS_PERSONALIZACAO.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 232 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\MEMORIAL_DESCRITIVO_TABELAS_PERSONALIZACAO.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 233 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Personalização - Spot\MEMORIAL_DESCRITIVO_TABELAS_PERSONALIZACAO.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 234 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Tamanho - Peso - Spot\DOCUMENTACAO_TAMANHOS_PESOS_SPOT.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 235 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Tamanho - Peso - Spot\DOCUMENTACAO_TAMANHOS_PESOS_SPOT.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 236 | Bitrix24\Vision360\APIs\API Fornecedores\Spot\Tamanho - Peso - Spot\INVENTARIO_TAMANHOS_PESOS_SPOT.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 237 | Bitrix24\Vision360\APIs\API Fornecedores\Só marcas\Especificação de API atualizada 2024.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 238 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\API - XBZ.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 239 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\Empresas_XBZ_Organizado.xlsx | lido por estrutura/cabeçalho — cadastro de 1.415 empresas (transportadoras/gravadoras) da XBZ; dados de empresas, não aproveitados linha a linha |
| 240 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\GetListaDeProdutos.txt | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 241 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\GUIA_API_XBZ_DADOS_REAIS.docx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 242 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\OFICIAL - ANALISE_EXAUSTIVA_PLANO_XBZ_vs_BD.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 243 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\OFICIAL - ANALISE_EXAUSTIVA_PLANO_XBZ_vs_BD.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 244 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\PLANO_IMPLEMENTACAO_XBZ_10_FASES.md | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 245 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\PLANO_IMPLEMENTACAO_XBZ_10_FASES.md.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 246 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\RAIOX_API_XBZ_20260223.xlsx | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 247 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\XBZ.txt | lido por estrutura — segredo em XBZ.txt (não copiado) |
| 248 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\XBZ_API__GuiaIntegracao__V001 (3).pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 249 | Bitrix24\Vision360\APIs\API Fornecedores\XBZ\XBZ_API__GuiaIntegracao__V001.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) |
| 250 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\09292019_230931_5d91648f5ae2e.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 251 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\2025-01-SCIF0001BR-negociacao-de-metas.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 252 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\362094682-Como-Tornar-Sua-Empresa-Autogerenciavel.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 253 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\532551516-analista-comportamental.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 254 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\602045485-eBook-8-Estrategias-Retencao-de-Talentos.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 255 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\605441029-Gestao-Por-Processos-Na-Pratica-Por-Onde-Comecar-Sua-Cultura-de-Processos-Claudio-Pires-Z-lib-org.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 256 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\688736896-Gestao-de-Pessoas.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 257 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\726982776-Bateria-Fatorial-de-Personalidade.docx | lido por estrutura — teste psicológico de terceiro (bateria fatorial); não aproveitado |
| 258 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\A Promo Brindes.docx | lido integralmente |
| 259 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\apl_bones_apucarana_nota_tecnica_2006.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 260 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\AP_CODEM_2013_1_7.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 261 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Aquisicao-Materiais-Servicos.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 262 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\b+ARTIGO+0224+-+2023-08-24.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 263 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\bitrix24_tarefas_no_bitrix24.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 264 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\cms_files_422876_1732210866br-infogrfico-estratgias-de-bonificao.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo |
| 265 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Documentação e Padronização de Processos BPM.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 266 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gerenciamento-Incidentes-ITIL.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 267 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gerenciamento-Mudancas-ITIL.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 268 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Guia de Integrações 2.0 - 09.02.2024.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) (guia de integração Loggi) |
| 269 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\JINGLE - PROMO BRINDES - 2026.docx | lido integralmente |
| 270 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Organograma - Abril 2025.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (ORGANOGRAMA.md:300) |
| 271 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Playbook Interno de Estruturação Comercial - Oficial.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 272 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Portal_Promo_Doc_BPMN.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (Portal_Promo_Doc_BPMN) |
| 273 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Portfólio 2025.pdf-1.pdf | lido integralmente — material de terceiro, curto; não descreve processo da Promo (portfólio Guarubox de caixas) |
| 274 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\RPA no Bitrix24, como automatizar tarefas rotineiras.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 275 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\SlidesSeminarioKanban_MO&GEP_2020_2.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 276 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas no Bitrix24.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 277 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tracking.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) (webhook de rastreio de transportadora) |
| 278 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Web Service - Manual 1.09.pdf | lido por estrutura/cabeçalho — documentação, catálogo ou inventário de fornecedor/API de terceiro (regra do brief: só estrutura) (web service Stricker) |
| 279 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Bitrix24 e Compras.docx | lido integralmente |
| 280 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Cargos e Funções - Promo Brindes.xlsx | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (Cargos e Funções) |
| 281 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Centro de Custos.docx | lido integralmente — plano de contas genérico de comunicação visual, não é o da Promo (ver C2-24) |
| 282 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Empresas - Inspiração - Modelagem - Cursos.xlsx | lido integralmente — só lista de links/sistemas de inspiração |
| 283 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Glossário - Vocabulário - Joaquim - Gestor.xlsx | lido integralmente |
| 284 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Listagem - Sistemas - Modelagem - Bitrix - 2026.xlsx | lido integralmente — só lista de links/sistemas de inspiração |
| 285 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Listagem de Monitoramento - RH.xlsx | lido por estrutura — lista de pessoas com risco de saída; dado pessoal, não aproveitado |
| 286 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Flow - Programa de Gestão - 2025\Flow - Programa de Gestão - Interligado ao Site.xlsx | lido integralmente |
| 287 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Flow - Programa de Gestão - 2025\Integração Bitrix - Apis - Diversos.xlsx | lido integralmente — planilha vazia (só cabeçalho) |
| 288 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Flow - Programa de Gestão - 2025\Flow - Programa de Gestão - Interligado ao Site\Flow - Programa de Gestão - Interligado ao Site.xlsx | lido integralmente |
| 289 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Flow - Programa de Gestão - 2025\Flow - Programa de Gestão - Interligado ao Site\Modelagem - Programas - Inspiração.xlsx | lido integralmente — só lista de links/sistemas de inspiração |
| 290 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Flow - Programa de Gestão - 2025\Flow - Programa de Gestão - Interligado ao Site\Modelagem - Programas - Inspiração1.xlsx | lido integralmente — só lista de links/sistemas de inspiração |
| 291 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\MANUAL_DE_GESTAO_DE_PROCESSOS.pdf | lido por estrutura (título, sumário e páginas iniciais) — material de terceiro (livro/e-book/apostila/artigo), não descreve processo da Promo |
| 292 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Atendimento Cliente.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 293 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Cadastro de Fornecedores.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 294 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Compra de Materiais e Serviços.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 295 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Pagar.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 296 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Receber.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 297 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Da Requisição ao Serviço.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 298 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Desligamento de empregado.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 299 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Incidentes ITIL.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 300 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Mudanças ITIL.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 301 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Melhoria em Processo.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 302 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Não conformidade.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 303 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Recrutamento e seleção.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 304 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Reembolso de Despesas.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 305 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Registro e integração de empregado.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 306 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Service Desk.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 307 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Serviços de Consultoria.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 308 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Férias.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 309 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de materiais.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 310 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Viagem.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 311 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Vendas.pdf | PDF só com imagem (fluxograma HEFLO, sem texto); já citado no manual como modelo genérico HEFLO (Visao_V2.md:480) |
| 312 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Criação\processo_criacao_artes.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 313 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Fechamento de Arquivos\processos_artes.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 314 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\processos_compras.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 315 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\Rotina Diária - Compras.xlsx | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 316 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 317 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Financeiro\processos_financeiro.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 318 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\processos_logistica.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 319 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística1.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 320 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística - Catalogado - Gaby.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 321 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotinas - Logística.xlsx | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 322 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processos_prospec_ativa.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 323 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processo_prospec_cadastro_bitrix.pdf | não relido — já citado no manual (conferido por grep em ~/projetos/_docs/ECOSSISTEMA) (processos/rotinas 2024: Visao_V2.md:466–470 e Parte 4) |
| 324 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Listagem de Compras a Chegar.xlsx | lido integralmente |
| 325 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Diversos - 2024.xlsx | lido integralmente |
| 326 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Entrega do Ponto RV.xlsx | lido integralmente |
| 327 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Instalação Empresa RV.xlsx | lido integralmente |
| 328 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Joaquim - Pessoal.xlsx | aberto e classificado — conteúdo pessoal do dono; não aproveitado |
| 329 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Mudança Endereço RV.xlsx | lido integralmente |
| 330 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Tarefas - Time Comercial.xlsx | lido integralmente |
| 331 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\00 - Tarefas - Padrão.xlsx | lido integralmente — modelo vazio |
| 332 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Skills - Ferramentas - Virtudes.xlsx | lido integralmente — modelo vazio |
| 333 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Tarefas - Comercial - Prospecção.xlsx | lido integralmente |
| 334 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Tarefas - Time - Auxiliar de Produção SP.xlsx | lido integralmente |
| 335 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Tarefas - Vanessa - Compras.xlsx | lido integralmente |
| 336 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx | lido integralmente (2 abas; linhas sensíveis não reproduzidas) |
| 337 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário 2.xlsx | lido integralmente (comparado com 336: 2 linhas novas) |
| 338 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário.xlsx | lido integralmente (comparado com 336: 13 linhas novas) |
| 339 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia 2.xlsx | lido integralmente |
| 340 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia.xlsx | lido integralmente (subconjunto do 339) |
| 341 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Adriele Melo - Logística.xlsx | lido integralmente — modelo vazio |
| 342 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Andrielle - Comercial.xlsx | lido integralmente |
| 343 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Danila - Diretora Financeiro.xlsx | lido integralmente |
| 344 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Dany - Prospecção Ativa.xlsx | lido integralmente |
| 345 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Emy - Prospecção Inteligência.xlsx | lido integralmente |
| 346 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Gabriel - Prospecção Inteligência.xlsx | lido integralmente |
| 347 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Gaby - Logística.xlsx | lido integralmente |
| 348 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Heloíza - Artes.xlsx | lido integralmente |
| 349 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Matheus - Artes.xlsx | lido integralmente |
| 350 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Náudia - Financeiro e RH.xlsx | lido integralmente |
| 351 | Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de São Paulo\Tarefas - Ana - Coordenação SP.xlsx | lido integralmente |
| 352 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Atividades.xlsx | lido integralmente |
| 353 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Atividades - Templates.xlsx | lido integralmente |
| 354 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Bate Papo Interno - Bitrix.xlsx | lido integralmente |
| 355 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - E-mails - Templates.xlsx | lido integralmente |
| 356 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Whatsapp - Templates.xlsx | lido integralmente |
| 357 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Tarefas Bitrix - Automação.xlsx | lido integralmente |
| 358 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\00 - Modelos - Templates - Mensagens.xlsx | lido integralmente |
| 359 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Tarefas\Modelos - Templates - Tarefas.xlsx | lido integralmente |
| 360 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Padronização - Tarefas - Modelos\Modelos - Tarefas - Templates - Copia.xlsx | lido integralmente |
| 361 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Padronização - Tarefas - Modelos\Modelos - Tarefas - Templates.xlsx | lido integralmente |
| 362 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\00 - Classificação de Tarefas.xlsx | lido integralmente |
| 363 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\00 - Glossário - Vocabulario - Tarefas.xlsx | lido integralmente |
| 364 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\00 - Meios - Execução de Tarefas.xlsx | lido integralmente |
| 365 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\00 - Prazos de Tarefas.xlsx | lido integralmente — já citado no manual (régua de prazos 5.11 / P43 / Visao_V2.md) |
| 366 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\00 - Tipos de Pendências - Tarefas.xlsx | lido integralmente — já citado no manual (régua de prazos 5.11 / P43 / Visao_V2.md) |
| 367 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Cadastro de de Tipos de Tarefas.xlsx | lido integralmente |
| 368 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Listagem de Tarefas _ Compromissos _ Rotinas.xlsx | lido integralmente — já citado no manual (régua de prazos 5.11 / P43 / Visao_V2.md) |
| 369 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Modelos - Tarefas - Templates - Criação de Proposta.xlsx | lido integralmente |
| 370 | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Motivos de Transporte - Interno.xlsx | lido integralmente — já citado no manual (régua de prazos 5.11 / P43 / Visao_V2.md) |
| 370 | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\PDI - Plano de Desenvolvimento Individual\637844959-Guia-completo-...PDI....pdf | lido por estrutura — guia de PDI de terceiro (14 p.; caminho longo, copiado à parte) |

### 3.2 Duplicatas (mesmo nome e tamanho de um arquivo já lido) — 70

| Caminho da duplicata | Original lido |
|---|---|
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\371530757-GPD-FALCONI.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\371530757-GPD-FALCONI.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\BPMN2_0_Poster_PT.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\BPMN2_0_Poster_PT.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf |
| Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Planejamento Estratégico\844948266-guia-passo-a-passo-planejamento-estrategico-atualizado.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Cultura Organizacional - Fit Cultural\844948266-guia-passo-a-passo-planejamento-estrategico-atualizado.pdf |
| Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\PHP_StrickerBRSoapClient_1.0\Manual Webservices BR v1.0.pdf | Bitrix24\Vision360\APIs\API Fornecedores\Spot\API\Manual Webservices BR v1.0.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\503450924-E-book-Growth-V4.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Growth\503450924-E-book-Growth-V4.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Listagem de Assunto de Tarefas.pdf | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Assunto de Tarefas.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Status - Ordem de Serviço.docx | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Tarefas e Status - Ordem de Serviço.docx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\371530757-GPD-FALCONI.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\371530757-GPD-FALCONI.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\BPMN2_0_Poster_PT.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\BPMN2_0_Poster_PT.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\E-book_-_Manual_de_gestão_por_processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\E-book_-_Manual_de_gestão_por_processos.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\gestao_por_processos_fnq.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\gestao_por_processos_fnq.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\guia-pratico-de-gestao-de-processos-v1-maio-de-2024.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\guia-pratico-de-gestao-de-processos-v1-maio-de-2024.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\iProcess-Guia-de-referencia-BPMN2_v20140124.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\iProcess-Guia-de-referencia-BPMN2_v20140124.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\POP-0001-ANEXO-A-Guia-simplificado-de-boas-praticas-em-modelagem.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\POP-0001-ANEXO-A-Guia-simplificado-de-boas-praticas-em-modelagem.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\Programas de Gestão de Processos.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Programas de Gestão de Processos.xlsx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Gestão de Processos\Treinamento BPMN 2.0 VP Consulting.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Treinamento BPMN 2.0 VP Consulting.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Metas e Resultados\700115333-EAG-Metas-SMART.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\700115333-EAG-Metas-SMART.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Metas e Resultados\717054308-Ebook-Metas-e-Resultados.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\717054308-Ebook-Metas-e-Resultados.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\638135760-OKR-Objetivos-e-Resultados-Chave.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\638135760-OKR-Objetivos-e-Resultados-Chave.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\684940489-OKR-Guia-na-pratica-G4-Educacao.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\684940489-OKR-Guia-na-pratica-G4-Educacao.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\700115333-EAG-Metas-SMART.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\700115333-EAG-Metas-SMART.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\712579687-OKR-1.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\712579687-OKR-1.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\717054308-Ebook-Metas-e-Resultados.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\717054308-Ebook-Metas-e-Resultados.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\718985865-71-Exemplos-de-OKR-para-inspirar-suas-metas-Blog-CoBlue.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\OKRs\718985865-71-Exemplos-de-OKR-para-inspirar-suas-metas-Blog-CoBlue.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\1. Apostila - Módulo 3 - Gestão de Processos.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\371530757-GPD-FALCONI.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\371530757-GPD-FALCONI.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\471612245-Documentacao-e-Padronizacao-de-Processos.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão - Métodos Ágeis\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\584752843-E-book-O-Guia-completo-para-aplicar-Processos-na-sua-Empresa.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide_Portuguese.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\ABPMP_CBOK_Guide__Portuguese.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\BPMN2_0_Poster_PT.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\BPMN2_0_Poster_PT.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\cms_files_24683_1643913533Checklist_para_mapeamento_de_processos_2022.xlsx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\Cópia de BPMN - Gestão de Processos.xlsx |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka-Ebook-BPM-Modelagem-BPMN.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\OKRs\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf | Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1\Gestão de Processos\dheka_-_Ebook_-_BPM_Por_Onde_Começar_a_Estudar.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Listagem de Assunto de Tarefas.pdf | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Listagem de Assunto de Tarefas.pdf |
| Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\TAREFAS A CONCLUIR.docx | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\TAREFAS A CONCLUIR.docx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\Modelos - Atividades - Templates.xlsx | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Atividades - Templates.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\Modelos - Bate Papo Interno - Bitrix.xlsx | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Bate Papo Interno - Bitrix.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\Modelos - E-mails - Templates.xlsx | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - E-mails - Templates.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\00 - Modelos - Templates\00 - Modelos - Templates - Mensagens\Modelos - Whatsapp - Templates.xlsx | Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Whatsapp - Templates.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Cadastro de de Tipos Tarefas.xlsx | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro de de Tipos Tarefas.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Cadastro Status de Tarefas.xlsx | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Cadastro Status de Tarefas.xlsx |
| Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Gestão de Tarefas - Cadastros - Modelos\Tarefas e Status - Ordem de Serviço.docx | Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\Tarefas e Status - Ordem de Serviço.docx |

### 3.3 Excluídos sem abrir — `Bitrix24\2022\Salesforce` (25)

Motivo: listas e planilhas do Salesforce de 2015–2022 com dados pessoais sensíveis de contatos (religião, time de futebol, hobby, personalidade, bairros/logradouros) e exportações de contatos de clientes; o brief manda excluir. Sistema anterior ao Bitrix, sem valor de processo para o ecossistema novo; a regra LGPD do manual (Parte 4.1: não coletar religião nem dado sensível, V5-38) já cobre o risco.

| Caminho | Situação |
|---|---|
| Bitrix24\2022\Salesforce\Listagem de Assunto de Tarefas.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Bairros.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Cargos dos Contatos.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Cargos.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Classificação da Conta.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Hobby, Lazer e Preferências.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Logradouros.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Opções de Assunto do Compromisso.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Origem da Conta.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Origem do Lead.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Personalidade e Perfil.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Prioridade de Tarefas.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Ramo de Atividade da Conta.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Ramo de Atividade de Fornecedores.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Religião.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Status de Tarefas.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Time de Futebol.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Tipos de Compromisso.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Listagem de Tipos de Tarefa.pdf | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Planilha de Contatos - Salesforce.xls | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Planilha de Contatos.xls | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Contatos csv\contatos csv.csv | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Contatos csv\report1444053592970.xls | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Contatos csv\sales force back up.xls | excluído sem abrir (dado sensível / contatos) |
| Bitrix24\2022\Salesforce\Telas\contatos csv 2.csv | excluído sem abrir (dado sensível / contatos) |
