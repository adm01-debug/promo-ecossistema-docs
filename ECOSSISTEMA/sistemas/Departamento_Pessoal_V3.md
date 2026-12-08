# Dossiê — Departamento Pessoal V3 (DP V3)

> Levantamento somente leitura feito em 06/12/2026. Nenhum repositório foi alterado.
> Etiquetas: **[REAL]** (existe no código e tem prova de uso ou dado), **[PARCIAL]** (existe no código, mas incompleto, simulado ou sem uso comprovado) e **[PLANEJADO]** (só em plano ou documento).
> **NÃO VERIFICADO** = não deu para provar. O motivo vem ao lado.
> Caminhos relativos referem-se a `~/projetos/Departamento_Pessoal_V3`, salvo indicação.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Departamento Pessoal V3 ("DP V3") | `AGENTS.md` |
| O que é, em uma frase | Sistema de RH e Departamento Pessoal da Promo Brindes: cadastro de colaboradores, admissão, ponto, férias, folha, benefícios, SST, desligamento e desenvolvimento (avaliação, PDI, treinamentos). | `inventario/estado/rotas.json` |
| Repositório | `adm01-debug/Departamento_Pessoal_V3` (GitHub **público**, não arquivado) | `gh repo view` (06/12) |
| Clone local | `~/projetos/Departamento_Pessoal_V3`. `main` em `debdb838d1` (2026-12-06), 32.220 commits | `git log -1` |
| Stack | React 19, TypeScript strict, Vite 8, Tailwind 4; backend Supabase (Postgres 17.6) com Edge Functions em Deno | `package.json`, `inventario/estado/banco.json` |
| Supabase oficial | `frjbfeamybqsejlvmqbl` | `AGENTS.md`; LEIA-ME do backup de 01/12 |
| App publicado | https://departamento-pessoal-v3.vercel.app (respondeu HTTP 200 em 06/12/2026) | `curl` |
| Deploy | Vercel ligado ao Git: merge na `main` vai para produção. Banco e funções sobem pelos workflows `canonical-migrations.yml` e `canonical-edge-functions.yml`. | `AGENTS.md`, `.github/workflows/` |
| Tamanho | 117 URLs, 111 telas, 92 itens de menu, 22 URLs só de admin, 7 públicas. 71 edge functions (mais `_shared`). 1.378 migrations. 378 tabelas no `types.ts`; 400 tabelas, 647 policies e 0 tabelas sem RLS no banco real. | `inventario/estado/rotas.json`; `ls supabase/functions`; `banco.json` (medido em 23/11/2026) |
| Estado declarado | "~80% pronto, em manutenção" | `AGENTS.md` |
| Saúde da `main` (06/12) | 5 issues `[falha-main]` abertas: CI&CD #1031, security probes #937, scoped migrations #926, inventário semanal #925, Edge Functions #768 | alerta automático da sessão |
| Gerações anteriores | `departamento-pessoal` (arquivado), `Departamento_Pessoal_V1` (privado, ativo, último push 28/08/2026), `departamento-pessoal-v2` (arquivado) | `~/Acervo-IA/sistemas/departamento-pessoal/LEIAME.md` |
| Sistemas absorvidos | People Hub V2 e My Place V2. A absorção só existe no papel; ver dossiê `People_Hub_V2.md`. | `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\LEIA-ME.txt` |

**Uso real (o que importa para o dono):** o banco de produção tem **1 empresa, 16 colaboradores, 1 batida de ponto, 121 registros de ponto, 4 folhas e 0 holerites**. A estrutura de departamentos e cargos é a de demonstração criada em 27/07/2026 (ver §3.10).
Fontes:
- backup de 01/12: `~/projetos/Departamento_Pessoal_V3 - Supabase/Departamento_Pessoal_V3_backup_2026-12-01/banco/dados/` (só contagem de linhas);
- `inventario/estado/banco.json` (23/11).

**Conclusão:** o sistema existe e está no ar, mas **não está em uso real pela empresa**. O `ESTADO_ATUAL.md` (16/08) já dizia que 12 de 13 colaboradores eram seed.

---

## 2. Papel e fronteiras

**O que o DP V3 é (papel):** dono do cadastro de pessoas que trabalham na Promo (colaborador, cargo, departamento, centro de custo, local de trabalho, time) e de tudo o que é trabalhista: admissão, contrato, ponto, férias, afastamentos, folha, benefícios, SST, eSocial e desligamento. Também cobre desenvolvimento: avaliação, metas e OKR, PDI, 9-box, treinamentos, clima e recrutamento.

**O que NÃO é:**
- **Não é a contabilidade.** A folha é calculada aqui, mas o fechamento oficial e as guias dependem da contabilidade externa. Existe o canal `/contabilidade/canal` para conversar com ela.
- **Não é o financeiro.** O Promo Finance V2 recebe o total da folha digitado à mão ou por CSV; não lê do DP. Evidência: `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61`.
- **Não é o relógio de ponto.** O registro legal continua no AtecSoft/Henry; o DP lê as batidas (planejado, §6).
- **Não é o provedor de identidade dos outros sistemas.** Não há SSO, API nem tabela compartilhada (ver §6.2).

**Fronteiras com outros sistemas (estado real):**

| Vizinho | Fronteira esperada | Estado | Evidência |
|---|---|---|---|
| Bitrix24 | DP **puxa** departamentos, usuários e cargos do Bitrix (`bitrix_to_local`) | [PARCIAL]: o código existe, mas **nunca rodou em produção** (`bitrix24_config` = 0 linhas e `bitrix24_sync_logs` = 0 em 01/12) | `supabase/functions/sincronizar-bitrix/index.ts:12,126,158,190,233`; backup 01/12 |
| Fator X V2 | Fator X deveria **espelhar** colaborador e cargo do DP | [PLANEJADO]: regra escrita, rotina não encontrada | `Fator_X_V2/AGENTS.md:122-126`; `Fator_X_V2/docs/agentes/regras-dominio.md:20-33` |
| Promo Finance V2 | Receber o total da folha | [PLANEJADO]: hoje é digitação ou CSV | `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61`; `docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md` (achados de 21/11) |
| Task Gifts, Champions, Visão, Zapp, Hello, Fuxico, Sentinela | Consumir colaboradores, cargos e departamentos | **Nenhum consome.** Task Gifts tem tabela `departments` própria (Tecnologia, Vendas, Marketing, RH); Sentinela tem `employees` própria. | grep nos repos (06/12); `Task_Gifts_V2/supabase/migrations/20251212193329_…sql:15,117-121`; `Sentinela_V2/supabase/migrations/20251218135239_…sql:2` |
| Contabilidade externa | Receber espelho de ponto, folha e documentos de admissão | [PARCIAL]: canal de mensagens existe (`contabilidade_threads`); exportação de folha nos layouts Domínio/Rubi só está no plano | `inventario/estado/rotas.json` (/contabilidade/canal); `docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md` |

---

## 3. Funcionalidades exaustivas

### 3.1 Todas as rotas (117 URLs)

Fonte: `inventario/estado/rotas.json`, gerado de `src/App.tsx` e `src/components/AppSidebar.tsx`, em sincronia com o commit `9209aeae51` (05/12/2026), 0 problemas. A tabela completa (rota, componente, arquivo, acesso e tabelas) está em `~/projetos/_tmp/claude/manual/ps/dp/rotas.txt`.

Legenda de acesso:
- **ADM** = só admin com MFA AAL2;
- **PROT** = qualquer usuário logado;
- **PUB** = sem login.

As etiquetas de maturidade seguem o placar do `ESTADO_ATUAL.md` (16/08): **0 telas TOTAL, 74 PARCIAL, 31 SUGERIDO, 4 MORTO**. Por isso, quase tudo é **[PARCIAL]**. Uma etiqueta individual por tela, atualizada para 12/2026, fica **NÃO VERIFICADO**: o placar é de agosto e o `funcionalidades.json` não foi revalidado ao vivo.

**Principal**

| Rota | O que faz (para leigo) | Acesso | Etiqueta |
|---|---|---|---|
| `/dashboard` | Painel geral do RH | PROT | [PARCIAL] |
| `/dashboard-executivo` | Indicadores para a diretoria | PROT | [PARCIAL] |
| `/indicadores-pessoal` | Turnover, absenteísmo e headcount | PROT | [PARCIAL] |
| `/colaboradores`, `/colaboradores/novo`, `/colaboradores/:id`, `/colaboradores/editar/:id` | Ficha do colaborador (149 campos) | PROT | [PARCIAL]: 16 linhas no banco |
| `/organograma` | Árvore de departamentos | PROT | [PARCIAL]: árvore de demonstração |
| `/passivo-trabalhista` | Estimativa de passivo trabalhista | PROT | [PARCIAL] |
| `/assistente-ia` | Chat de IA sobre RH (DeepSeek Flash) | PROT | [PARCIAL]: sem `DEEPSEEK_API_KEY` responde "não configurado" (`supabase/functions/_shared/aiProvider.ts:4-17`) |
| `/portal` | "Meu Portal" do colaborador. Abas: visão geral, financeiro, documentos, meus dados, pesquisas, regimento | PROT | [PARCIAL] |

**Estrutura**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/empresas`, `/empresas/novo`, `/empresas/editar/:id` | Empresas (matriz e filial) | PROT | [PARCIAL]: 1 empresa real ("TIME \| PROMO BRINDES") mais 1 seed de E2E |
| `/departamentos` | Cadastro de departamentos | PROT | [PARCIAL] |
| `/cargos` | Cadastro de cargos com CBO | PROT | [PARCIAL] |
| `/cargos-salarios` | Plano de Cargos e Salários: fatores, grades, pesquisa salarial, avaliação de cargo | PROT | [PARCIAL]: `pcs_planos` = 0 linhas |
| `/centros-custo` | Centros de custo | PROT | [PARCIAL]: 0 linhas |
| `/locais-trabalho` | Locais de trabalho | PROT | [PARCIAL]: 5 locais fictícios |

**Gestão de Pessoas**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/admissoes` | Kanban de admissão (10 colunas). **Fluxo escolhido pelo dono (C7, v1.5; C7-B-02; origem corrigida em C8-1-01, C8, v1.5):** é o modelo genérico do HEFLO "Registro e Integração de Novo Empregado" (servidor `Departamento Pessoal\01 - Ideias e Requisitos\Departamento - RH\03 - Sistemas - Modelagem - RH - Gestão de Talentos\Registro-Integracao-Novo-Empregado-Diagrama.png`), não um desenho próprio da Promo; o dono o escolheu e o converteu para BPT do Bitrix24 (dez/2025) — RH pede documentos (espera 5 dias), arquiva, registra e inscreve em benefícios; em paralelo, Infraestrutura (layout da mesa, móveis, equipamento), Telecomunicações (telefone, ramal, teste) e Suporte TI (desktop, rede, e-mail, acessos); 3 dias de sincronização ao fim. O `/admissoes` herda esse fluxo (`~/Acervo-IA/projetos-claude/Ti01/QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/docs/PROCESSO_ONBOARDING_RESUMO_v2.md:1-55`). **Regras do modelo original que a conversão perdeu (C8, v1.5; C8-1-02, C8-4-03):** o RH decide se há mobiliário e ativos de TI a preparar e só então aciona Infraestrutura e Suporte TI; o ramal (Telecomunicações) só é pedido se a instalação do telefone for necessária; a Infraestrutura propõe o layout da mesa e o RH valida em até 2 dias úteis — sem resposta no prazo, a montagem segue; se o RH diz que não está pronta, volta para a Infraestrutura; o Coordenador de TI confere a entrega na véspera do início e prioriza o que falta; a Administração de RH agenda a data de início e o Recrutamento faz a integração. Os prazos "espera 5 dias" e "3 dias de sincronização" vêm da conversão, não do modelo nem de regra da Promo — NÃO VERIFICADO; confirmar com o RH antes de usar no `/admissoes`; validação da mesa em 2 dias úteis (DD-130, decidido pelo dono em 08/12/2026). Cópia do mesmo BPMN: servidor `Visão\Gestão\Departamentos\Material - Diversos\` | PROT | [PARCIAL]: 8 linhas |
| `/onboarding` | Trilhas e tarefas de integração | PROT | [PARCIAL] |
| `/desligamentos` | Fluxo de desligamento (13 status, 10 etapas) | PROT | [PARCIAL]: 2 linhas |
| `/movimentacoes` | Promoção, transferência, mudança salarial | PROT | [PARCIAL] |
| `/lotacoes` | Lotação por local e centro de custo | PROT | [PARCIAL] |
| `/avaliacao`, `/avaliacao/ninebox-preview` | Avaliação. Abas: ciclos, metas/OKR, feedbacks 360, PDIs, 9-box, competências, auditoria | PROT | [PARCIAL]: o preview usa mock (`src/components/avaliacao/nineBoxMock.ts`) |
| `/treinamentos` | Cursos, turmas, trilhas e certificados | PROT | [PARCIAL] |
| `/pesquisas-clima` | Clima, eNPS, pulse, saída, onboarding, 360 | PROT | [PARCIAL] |
| `/recrutamento` | Vagas e pipeline (Triagem, Entrevista, Teste Técnico, Proposta, Contratado) | PROT | [PARCIAL] |
| `/medidas-disciplinares` | Advertência e suspensão, com ciência por link | PROT | [PARCIAL] |
| `/premiacoes` | "Premiações 10/10": campanhas, regras, simulador, pagamentos, auditoria | PROT | [PARCIAL] |
| `/sindicatos` | Sindicatos e convenções | PROT | [PARCIAL] |
| `/times` | Times (líder, departamento) | PROT | [PARCIAL]: 2 times de teste |

**Tempo e Ausências**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/ponto` | Registro e espelho de ponto, importação de AFDT, assinatura de espelho | PROT | [PARCIAL]: 1 batida, 121 registros |
| `/ponto/kiosk` | Ponto em quiosque (PIN e biometria) | PROT | [PARCIAL] |
| `/admin/ponto/divergencias` | Divergências AFDT × sistema | ADM | [PARCIAL] |
| `/banco-horas`, `/horas-extras`, `/faltas`, `/afastamentos` | Banco de horas, HE, faltas, afastamentos (12 tipos) | PROT | [PARCIAL] |
| `/ferias`, `/ferias/programacao` | Férias e programação anual (rascunho → gestor → RH → convertido) | PROT | [PARCIAL]: 15 linhas |
| `/escalas`, `/turnos`, `/jornadas`, `/feriados` | Jornada de trabalho | PROT | [PARCIAL] |
| `/controle-acesso` | Controle de acesso físico | ADM | [PARCIAL] |

**Remuneração**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/folha`, `/folha/calcular`, `/folha/compliance` | Cálculo, fechamento e reabertura da folha | PROT | [PARCIAL]: 4 folhas. Há 2 motores de INSS divergentes (`ESTADO_ATUAL.md`). |
| `/holerites` | Holerites e distribuição | PROT | [PARCIAL]: 0 holerites |
| `/rubricas` | Rubricas da folha | PROT | [PARCIAL] |
| `/beneficios`, `/beneficios/novo`, `/beneficios/:id/editar` | Benefícios e elegibilidade | PROT | [PARCIAL] |
| `/vales`, `/descontos`, `/convenios`, `/pensoes` | VT, VA, descontos, consignado, pensão alimentícia | PROT | [PARCIAL] |
| `/planos-saude`, `/seguros-vida` | Saúde e seguro | PROT | [PARCIAL] |
| `/despesas` | Reembolso, adiantamento, viagem | PROT | [PARCIAL] |
| `/provisoes` | Provisão de férias, 13º e encargos | PROT | [PARCIAL] |
| `/contabilidade`, `/contabilidade/canal` | Lançamentos contábeis e canal com o escritório | PROT | [PARCIAL] |
| `/obrigacoes-fiscais` | Guias INSS/FGTS/IRRF e DCTFWeb | PROT | [PARCIAL]: simulado |
| `/financeiro-bancario` | CNAB e PIX em lote | PROT | [PARCIAL]: simulado, sem chamador de `cnab-remessa` e `pix-lote` |

**Documentos e Compliance**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/documentos`, `/assinaturas`, `/gerador-documentos` | Documentos, assinatura eletrônica, modelos | PROT | [PARCIAL] |
| `/esocial` | Eventos eSocial | PROT | [PARCIAL]: `ESOCIAL_SIMULATE`; 0 eventos |
| `/lgpd` | Consentimentos, retenção, solicitações do titular | ADM | [PARCIAL] |
| `/canal-etica` | Canal de denúncia | PROT | [PARCIAL] |
| `/auditoria` | Trilha de auditoria | PROT | [PARCIAL] |
| `/configuracoes/contratos-templates`, `/contratos-gerados` | Modelos e contratos gerados | ADM | [PARCIAL] |

**SST (Saúde e Segurança do Trabalho)**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/sst`, `/epis`, `/exames` | Painel SST, EPIs, exames ocupacionais | PROT | [PARCIAL] |
| `/admin/sst/agendamentos`, `/aso`, `/cat`, `/clinicas`, `/dashboard`, `/epis`, `/extintores`, `/regimento` | ASO, CAT, clínicas, extintores, regimento interno | ADM | [PARCIAL] |

**Administração**

| Rota | O que faz | Acesso | Etiqueta |
|---|---|---|---|
| `/configuracoes`, `/usuarios`, `/backup`, `/seguranca` | Configuração, usuários, backup, segurança | ADM | [PARCIAL] |
| `/admin/operacao`, `/admin/security`, `/admin/telemetria`, `/admin/idempotencia`, `/admin/diagnostico-migracao` | Operação e observabilidade | ADM | [PARCIAL] |
| `/importacao`, `/integracoes`, `/relatorios`, `/workflows`, `/comunicacao-interna` | Importação, integrações, relatórios, workflows, comunicados | PROT | [PARCIAL]: `integracoes` = 0 linhas |
| `/calculadora-rescisao` | Simulador de rescisão | PROT | [PARCIAL] |
| `/promo-brindes`, `/promo-brindes/vinculos` | Catálogo de brindes internos (nome, categoria, preço, estoque) e vínculo brinde × time | PROT | [PARCIAL]: 2 brindes. Serve para kit de onboarding e premiação, não é o catálogo comercial (`src/pages/PromoBrindesPage.tsx`, `VinculosPromoPage.tsx:117`). |

**Públicas e outras**

| Rota | O que faz | Acesso |
|---|---|---|
| `/login`, `/auth/callback` | Login (e-mail ou gov.br) | PUB |
| `/contratacao` | Portal público para o candidato aprovado enviar documentos | PUB |
| `/assinar-contrato/:token` | Assinatura de contrato por link | PUB |
| `/ciencia-medida/:token` | Ciência de medida disciplinar por link | PUB |
| `/verificar-contrato`, `/verificar-contrato/:hash` | Verificação pública de autenticidade | PUB |
| `/perfil`, `/notificacoes`, `/design-system`, `/*` (404) | Perfil, notificações, vitrine de design, página não encontrada | PROT |

### 3.2 Todas as edge functions (71)

Fontes:
- código: `supabase/functions/*/index.ts`;
- publicação: o backup de 01/12 (`…/backup_2026-12-01/funcoes_publicadas/`) lista **todas as 71 publicadas** em produção;
- funções "sem chamador": `inventario/estado/edges.json` (23/11);
- segredos: só os **nomes** extraídos de `Deno.env.get`, nunca os valores.

**Agrupadas por área.** "Sem chamador" = nada no frontend nem em cron invoca a função.

| Área | Funções | O que fazem | Etiqueta |
|---|---|---|---|
| Acesso e segurança | `auth-login` (Turnstile, anti-força-bruta), `auth-gov-br` (SSO gov.br), `admin-usuarios` (convidar e desativar), `criptografia` (`ENCRYPTION_MASTER_KEY`), `rateLimit`, `upload-certificado` (A1 .pfx), `validar-biometria` | Login, MFA, gov.br, certificado digital | [PARCIAL] |
| Gateway de dados | `external-db-bridge` (810 linhas): toda chamada `.rpc()` do frontend passa por ele, com allowlist de RPC, CSRF, rate limit e isolamento por `empresa_id` | Porta única de acesso ao banco | [REAL] (uso pelo app) |
| Folha | `calcular-folha` (807 linhas, AAL2), `fechar-folha`, `reabrir-folha`, `calcular-13-salario`, `calcular-ferias`, `calcular-provisoes`, `calcular-rescisao`, `gerar-holerite`, `distribuir-holerites`, `folha-metrics` (alerta no Slack), `adiantamento-salarial`, `emprestimo-consignado` (sem chamador), `pagar-desligamento` | Cálculo trabalhista | [PARCIAL] |
| Governo | `enviar-esocial` (`ESOCIAL_SIMULATE`), `fgts-digital`, `dctfweb`, `gerar-guias`, `tabelas-dominio` (CBO/CNAE/IRRF/INSS, sem chamador) | eSocial, FGTS Digital, DCTFWeb | [PARCIAL]: simulados |
| Bancos | `cnab-remessa` (sem chamador), `pix-lote` (sem chamador, `PIX_APROVACAO_DUPLA_CENTAVOS`) | Pagamento em lote | [PARCIAL] |
| Ponto | `processar-ponto`, `processar-ponto-offline` (`PONTO_HASH_SECRET`, `POINT_COLLECTOR_SECRET`), `parse-afdt`, `gerar-afd`, `gerar-aej`, `ingest-ponto-rep` (coletor AtecSoft, `verify_jwt=false`, sem chamador no app) | Ponto eletrônico e arquivos legais | [PARCIAL] |
| Documentos | `gerar-contrato-pdf`, `gerar-medida-disciplinar-pdf`, `gerar-ltcat-os`, `gerar-pgr`, `assinaturaDigital`, `OCR`, `process-document-ocr` (0 chamadores), `admissao-publica` (uploads do portal público) | PDFs e OCR | [PARCIAL] |
| Comunicação | `enviar-email-admissao` (Resend), `alertas-dp` (Resend), `enviar-relatorio` (Resend), `notificacao`, `whatsapp-config`, `whatsapp-send` (Evolution API; 32 logs de mensagem em 01/12) | E-mail e WhatsApp | [PARCIAL]: WhatsApp tem envio real registrado |
| IA | `assistente-ia` (DeepSeek), `alertas-preditivos` (turnover e absenteísmo; `OPENAI_API_KEY`/`AI_GATEWAY_*`), `training-image-generate`, `training-image-dispatch` (fila, sem chamador) | IA | [PARCIAL] |
| Integrações | `sincronizar-bitrix` (puxa do Bitrix24), `integracao` (0 chamadores), `importacao`, `exportacao`, `webhook` (entrada com HMAC, `WEBHOOK_SECRET`), `disparo-webhooks` (saída com HMAC, `WEBHOOK_DISPATCH_KEY`), `consultarCEP` (BrasilAPI/ViaCEP), `consultarCNPJ` (BrasilAPI), `metabase-embed` | Ver §6 | [PARCIAL] |
| Operação | `healthcheck`, `metrics` (Prometheus, sem chamador), `metricas`, `cache`, `limpeza`, `backup`, `backup-automatico`, `processar-agendamentos` (cron, `CRON_SECRET`), `auditoria`, `relatorio`, `warmup` (só publicada; sem chamador) | Manutenção | [PARCIAL] |

Lista alfabética completa (71): OCR, adiantamento-salarial, admin-usuarios, admissao-publica, alertas-dp, alertas-preditivos, assinaturaDigital, assistente-ia, auditoria, auth-gov-br, auth-login, backup, backup-automatico, cache, calcular-13-salario, calcular-ferias, calcular-folha, calcular-provisoes, calcular-rescisao, cnab-remessa, consultarCEP, consultarCNPJ, criptografia, dctfweb, disparo-webhooks, distribuir-holerites, emprestimo-consignado, enviar-email-admissao, enviar-esocial, enviar-relatorio, exportacao, external-db-bridge, fechar-folha, fgts-digital, folha-metrics, gerar-aej, gerar-afd, gerar-contrato-pdf, gerar-guias, gerar-holerite, gerar-ltcat-os, gerar-medida-disciplinar-pdf, gerar-pgr, healthcheck, importacao, ingest-ponto-rep, integracao, limpeza, metabase-embed, metricas, metrics, notificacao, pagar-desligamento, parse-afdt, pix-lote, process-document-ocr, processar-agendamentos, processar-ponto, processar-ponto-offline, rateLimit, reabrir-folha, relatorio, sincronizar-bitrix, tabelas-dominio, training-image-dispatch, training-image-generate, upload-certificado, validar-biometria, webhook, whatsapp-config, whatsapp-send.

Diferenças entre código e publicado:
- `warmup` está publicada, mas não tem pasta no repositório.
- `admin-usuarios` e `whatsapp-config` estão no repositório, mas não aparecem em `funcoes_publicadas` de 01/12.
- `metabase-embed` aparece em `funcoes_so_no_supabase` do backup de 28/11.
- **NÃO VERIFICADO**: estado do deploy das funções após 01/12. O workflow `canonical-edge-functions` está vermelho (issue #768).

Funções públicas (`verify_jwt = false` em `supabase/config.toml`): `auth-login`, `auth-gov-br`, `healthcheck`, `metrics`, `admissao-publica`, `ingest-ponto-rep`, `webhook`, `disparo-webhooks`.

### 3.3 Tabelas principais (entidades)

São 378 tabelas no `src/integrations/supabase/types.ts`. As que importam para o desenho do fluxo:

| Entidade | Tabela | Campos que importam | Linhas em 01/12 |
|---|---|---|---|
| Empresa | `empresas` | 29 colunas (matriz e filial, CNPJ, regime) | 2 (1 real + 1 seed E2E) |
| Departamento | `departamentos` | `nome`, `codigo_centro_custo`, `departamento_pai_id` (hierarquia), `gestor_id`, `responsavel_id`, `ativo` | 11 |
| Cargo | `cargos` | `nome`, `cbo`, `departamento_id`, `nivel_hierarquico`, `salario_base`, `requisitos`, `descricao`, `version` | 14 |
| Faixa salarial | `cargo_faixas_salariais`, `pcs_*` | grades, fatores, pesquisa salarial | `pcs_planos` = 0 |
| Colaborador | `colaboradores` | 149 colunas, entre elas: `cargo` (texto) + `cargo_id`, `cbo`, `departamento` (texto), `centro_custo_id`, `local_trabalho_id`, `supervisor_id`, `gestor_ferias_id`, `time_id`, `bitrix_id`, `bitrix_sync_status`, `timeman_*`, `codigo_firebird`, `unidade`, `user_id` | 16 |
| Time | `times` | `departamento_id`, `lider_id` | 2 (teste) |
| Centro de custo / local | `centros_custo`, `locais_trabalho`, `lotacoes`, `colaborador_lotacoes` | — | 0 / 5 / — |
| Usuário e papel | `profiles`, `user_roles`, `permissions`, `role_permissions`, `user_empresas`, `user_mfa` | — | `user_roles` = 12 |
| Ponto | `batidas_ponto` (imutável, com hash), `registros_ponto`, `periodos_ponto`, `ponto_rep_*` (staging do AtecSoft), `afdt_*`, `ponto_espelhos_assinados` | — | 1 / 121 / — / 0 |
| Folha | `folhas_pagamento`, `itens_folha`, `rubricas_folha`, `holerites`, `provisoes_*` | — | 4 / — / — / 0 |
| Férias | `ferias`, `ferias_programacao`, `ferias_solicitacoes`, `periodos_aquisitivos` | — | 15 |
| Admissão / desligamento | `admissoes`, `admissao_tokens`, `documentos_admissao`, `desligamentos`, `homologacoes_rescisao`, `verbas_rescisorias` | — | 8 / 2 |
| Integração | `bitrix24_config`, `bitrix24_sync_logs`, `webhooks_config`, `webhooks_logs`, `integracoes`, `whatsapp_*` | — | 0 / 0 / 0 / 0 / 0 / 32 logs |
| Desenvolvimento | `ciclos_avaliacao`, `metas_okrs`, `feedbacks_360*`, `pdi_plano_desenvolvimento`, `pdis`, `competencias_*`, `treinamentos`, `trilhas_aprendizado`, `pesquisas*` | — | NÃO VERIFICADO |
| Recrutamento | `vagas`, `vaga_etapas`, `candidatos`, `candidaturas`, `recrutamento_*`, `triagem_notas` | — | NÃO VERIFICADO |
| Premiação | `premiacoes_campanhas`, `_regras`, `_pagamentos`, `_auditoria`, `_alertas`, `_roi_cenarios`, `_cenarios_simulacao` | — | NÃO VERIFICADO |
| Brinde interno | `promo_brindes`, `times_brindes` | nome, categoria, preço, estoque | 2 |

### 3.4 Enums de status (para desenhar os fluxos)

Enums do banco (`src/integrations/supabase/types.ts`):
- `app_role`: admin, gestor, rh, user, supervisor, coordenador
- `status_colaborador`: ativo, ferias, afastado, desligado, pendente. O CHECK em `colaboradores.status` usa "admissao" no lugar de "pendente".
- `etapa_admissao`: solicitacao, documentos, validacao, pendente, exame, contrato, assinatura, esocial, concluida, cancelada
- `programacao_ferias_status`: rascunho, sugerido_gestor, aprovado_gestor, aprovado_rh, convertido, rejeitado, cancelado
- `status_folha`: aberta, calculada, fechada, paga
- `status_afastamento`: ativo, encerrado, cancelado, prorrogado
- `tipo_afastamento`: 12 valores, de doenca a suspensao_disciplinar, mais outros
- `tipo_contrato`: clt, pj, estagiario, temporario, intermitente, aprendiz
- `tipo_desligamento`: sem_justa_causa, justa_causa, pedido_demissao, acordo, fim_contrato, falecimento
- `tipo_evento_folha`: provento, desconto, informativo

CHECKs nas migrations (tabela.coluna → valores):

| Tabela.coluna | Valores |
|---|---|
| `admissoes.status` | rascunho, em_andamento, concluido, cancelado |
| `ferias.status` / `ferias.tipo` | programada, aprovada, em_gozo, concluida, cancelada / regular, abono, coletiva |
| `folhas_pagamento.status` / `.tipo` | rascunho, calculada, fechada, paga, cancelada / mensal, 13_primeira, 13_segunda, complementar, rescisao |
| `periodos_aquisitivos.status` | em_aquisicao, adquirido, vencido, gozado, pago |
| `pontos.status` | normal, falta, atraso, hora_extra, justificado |
| `periodos_ponto.status` | aberto, fechado, processado |
| `ajustes_ponto.status` | pendente, aprovado, rejeitado |
| `solicitacoes_ajuste_ponto.status` | rascunho, enviado, aprovado, recusado |
| `ponto_rep_lotes.status` | recebido, processado, parcial, erro |
| `registros_ponto.tipo_dia` | normal, feriado, compensado, folga, falta, atestado, ferias, licenca |
| `asos.status` | rascunho, emitido_clinica, recebido_rh, validado, arquivado, cancelado |
| `exames_agendamentos.status` | agendado, confirmado, realizado, cancelado, faltou, reagendado |
| `epis_fichas.status` | pendente, assinada, recusada, cancelada |
| `contratos_gerados.status` | rascunho, gerado, enviado, assinado, cancelado |
| `documentos_assinatura.status` | pendente, assinado, recusado, expirado |
| `despesas.status` / `.tipo` | rascunho, pendente, aprovado, rejeitado, integrado_folha, pago, cancelado / reembolso, adiantamento, despesa_viagem, material, alimentacao, transporte, outro |
| `adiantamentos_salariais.status` | pendente, aprovado, rejeitado, pago, cancelado |
| `emprestimos_consignados.status` | ativo, quitado, suspenso, cancelado |
| `holerite_distribuicoes.status` | enfileirado, enviado, falhou |
| `metas_okrs.status` | rascunho, ativo, concluido, pausado, cancelado |
| `pdi_plano_desenvolvimento.status` | pendente, em_andamento, concluido, cancelado |
| `treinamento_instancias.status` | planejado, em_curso, concluido, cancelado |
| `recrutamento_entrevistas.status` | agendada, realizada, cancelada, reagendada |
| `pcs_planos.status` | rascunho, em_avaliacao, ativo, arquivado |
| `contabilidade_threads.status` | aberto, respondido, resolvido, arquivado |

Status de workflow no frontend (`src/constants/workflow-status.ts`):
- `FERIAS_STATUS`: solicitada, em_analise, aprovada, rejeitada, cancelada, agendada, em_gozo, concluida, pendente_aprovacao, vencida
- `DESLIGAMENTO_STATUS` (13): rascunho, pendente, em_andamento, aguardando_aprovacao, aprovado, rejeitado, calculado, em_homologacao, homologado, pago, concluido, finalizado, cancelado
- `DESLIGAMENTO_ETAPA`: iniciado, comunicacao, documentacao, calculo_rescisao, pagamento, homologacao, esocial, devolucao_equipamentos, revogacao_acessos, concluido
- `PESQUISA_TIPO`: clima, engajamento, enps, pulse, saida, onboarding, 360, ad_hoc
- `VAGA_STATUS`: rascunho, aberta, pausada, encerrada, preenchida, cancelada, arquivada
- `CICLO_AVALIACAO_TIPO`: inclui okr, pdi, 360
- Sequência de homologação da rescisão (`src/services/rescisaoService.ts:25`): rh → financeiro → juridico → colaborador

Colunas dos kanbans:
- **Recrutamento** (`src/components/recrutamento/pipelineEtapas.ts:26-36`): Triagem → Entrevista → Teste Técnico → Proposta → Contratado
- **Admissão** (`src/components/admissoes/kanbanComum.ts:219-282`): Solicitação → Documentos → Validação → Exame → Contrato → Pendente → Assinatura → eSocial → Concluída / Cancelada

### 3.5 Departamentos e cargos cadastrados no código

**Resumo para o dono:**
- **O código do DP V3 não tem o organograma real da Promo Brindes.** Tudo o que há em código e no banco é demonstração, mock ou lista genérica.
- A estrutura real existe só nos documentos do servidor: o Plano de Cargos e Salários 2026 e a planilha "Processos e Estrutura".
- O caminho previsto para trazer o real ao sistema é o sync do Bitrix24, que nunca rodou.

Abaixo, as cinco fontes, da mais confiável para o organograma à menos.

#### A) Estrutura real da empresa — documentos do servidor (fonte para o ORGANOGRAMA)

**A.1 Polos e departamentos.** Fonte: `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\01 - Ideias e Requisitos\…\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, aba DEPARTAMENTOS, linhas 2-12. Cópia em `~/projetos/_tmp/claude/manual/ps/copias/dp/srv/14_PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`.

| Departamento | Polo |
|---|---|
| COMERCIAL | RV (Rio Verde) |
| COMPRAS | RV |
| LOGÍSTICA | RV |
| FINANCEIRO | RV |
| RH - DEPARTAMENTO PESSOAL | RV |
| ARTES | RV |
| TI | RV |
| EXPEDIÇÃO | SP (São Paulo) |
| MANUSEIO E EMBALAGENS | SP |
| TRIAGEM | SP |
| GRAVAÇÃO | SP |

Polos (aba POLOS): RIO VERDE e SÃO PAULO.

**A.2 Cargos do Plano de Cargos e Salários 2026.** Fonte: `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\`, um arquivo por departamento. Cópias em `~/projetos/_tmp/claude/manual/ps/copias/dp/srv/20..30_*.xlsx`. Só os textos foram extraídos; salários não foram lidos nem copiados.

| Departamento | Cargo | Níveis | CBO |
|---|---|---|---|
| Comercial – SDR | Assistente de Vendas – SDR ("prospecção ativa, auxilia 02 vendedores closer") | 1.1–1.3 (Jr/Pl/Sr) | 3541-25 |
| Comercial – Closer | Executivo de Vendas (Closer) | 2.1–2.3 | 5211-05 |
| Comercial (Full) | Coordenador de Vendas (Closer) | 3.1–3.3 | 1423-20 |
| Compras | Auxiliar Administrativo – Compras | único | 4110-05 |
| Compras | Assistente Administrativo – Compras | Jr/Pl/Sr | 4110-10 |
| Compras | Analista de Compras (Comprador) | Pl/Sr | 3542-05 |
| Compras | Coordenador de Compras | Jr/Pl/Sr | 3542-10 |
| Departamento Pessoal | Assistente (Auxiliar) de DP | Jr/Pl/Sr | 4110-30 |
| Departamento Pessoal | Analista de DP (Analista de folha de pagamento) | Jr/Pl/Sr | 4131-05 |
| Financeiro | Auxiliar Administrativo Financeiro | único | 4110-05 |
| Financeiro | Assistente Administrativo Financeiro | Jr/Pl/Sr | 4110-10 |
| Financeiro | Analista Administrativo Financeiro | Jr/Pl/Sr | 2521-05 |
| Financeiro | Coordenador Financeiro | Jr/Pl/Sr | 4101-05 |
| Financeiro | Diretor Financeiro | — | não informado |
| Importação | Auxiliar de Importação | — | 4110-45 |
| Recursos Humanos | Assistente de RH | Jr/Pl/Sr | não informado |
| Recursos Humanos | Analista de RH | Jr/Pl/Sr | 2524-05 |
| Recursos Humanos | Coordenador de RH | Jr/Pl/Sr | não informado |

Observações sobre o PCS:
- A planilha do Diretor Financeiro cita o ocupante; o nome foi omitido.
- Os arquivos de **Artes, Estoque e Triagem, Expedição e Logística, Gravação e Manuseio e Embalagem** são cópias **não preenchidas** do modelo do Financeiro. Para esses departamentos, o PCS 2026 não define cargo.
- "Importação" aparece no PCS, mas não na aba DEPARTAMENTOS. "Estoque e Triagem" aparece no PCS como departamento, enquanto a aba DEPARTAMENTOS lista "TRIAGEM" (SP).

**A.3 Hierarquia de gestão.** Fonte: `09_Rotina - Departamento Pessoal - 2026.xlsx`, coluna INTEGRANTES.
- Coordenações citadas: Coordenador de Compras, Coordenador de Produção, Coordenador de Manuseio, Coordenador de Logística, Coordenador de Expedição, Coordenação de Estoque e Triagem e Coordenador de Gravação.
- Todas reportam à direção (o dono).
- Diretriz comercial na mesma planilha: "CRIAR 05 TIMES DE 02 CLOSER E 01 SDR" e "01 Design vai atender 02 Times ou seja 04 Vendedores".

**A.4 Descrições de cargo no servidor** (só documentos de função, sem dados pessoais):
- Analista de Departamento Pessoal (pdf);
- Analista de Recursos Humanos (pdf);
- Assistente de Departamento Pessoal (pdf);
- Assistente de Compras (docx);
- Coordenador de Compras (docx);
- "CBO 354210 Supervisor de compras";
- pasta "Operador de Serigrafia" (cargo da Gravação, ainda sem PCS).

**Não aberto, por regra do dono** (contém nomes e salários):
- `Colaboradores - Rio Verde.xlsx` e `Colaboradores - São Paulo.xlsx`;
- `Relação - Cargos e Salários.xlsx`;
- `Listagem de Colaboradores.xlsx`;
- `Organograma - Promo Brindes - Rio Verde.xlsx` e `Organograma - Promo Brindes - São Paulo.xlsx`;
- `Time Promo Brindes - 2M.xlsx`.

O organograma oficial com pessoas está nesses arquivos. Para usar, o dono precisa autorizar a leitura.

#### B) Banco de produção do DP V3 (dado de demonstração, criado em 27/07/2026)

Fonte: backup de 01/12/2026, `…/backup_2026-12-01/banco/dados/public.departamentos__bda57a.sql.gz` e `public.cargos__6afeba.sql.gz`. Foram lidos só nome, hierarquia, CBO e nível; o salário não foi lido.

Departamentos (11), no formato nome → departamento pai (centro de custo):
- Diretoria (CC-001), raiz
  - Administrativo (CC-002)
    - Atendimento (CC-010)
  - Financeiro (CC-003)
  - Recursos Humanos (CC-004)
  - Marketing (CC-006)
    - Comercial (CC-005)
  - Tecnologia (CC-007)
    - Produção (CC-008)
    - Logística (CC-009)
- Teste Devin QA (sem CC), lixo de teste criado em 05/10/2026

Nenhum departamento tem `gestor_id` preenchido. A hierarquia não reflete a Promo: Comercial está sob Marketing, e Produção e Logística estão sob Tecnologia.

Cargos (14). Nenhum tem `departamento_id`, ou seja, não há vínculo cargo → departamento.

| Cargo | CBO | Nível hierárquico |
|---|---|---|
| Diretor Presidente (cadastrado 2×, duplicado) | 1231-05 | 1 |
| Gerente Comercial | 1423-05 | 2 |
| Gerente Administrativo | 1411-05 | 2 |
| Analista de RH | 2524-05 | 3 |
| Analista Contábil | 2522-10 | 3 |
| Analista Financeiro | 2521-05 | 3 |
| Assistente Administrativo | 4110-05 | 4 |
| Vendedor Interno | 5211-10 | 4 |
| Designer Gráfico | 2624-05 | 4 |
| Motorista | 7823-05 | 4 |
| Auxiliar de Produção | 7832-05 | 5 |
| Estoquista | 4141-05 | 5 |
| Auxiliar de Limpeza | 5143-20 | 5 |

Locais de trabalho no banco: Sede Administrativa (São Paulo/SP), Fábrica – Galpão 1 (Guarulhos/SP), Centro de Distribuição (Cajamar/SP), Filial Rio de Janeiro (RJ), Showroom Vila Olímpia (SP). **São fictícios**: os polos reais são Rio Verde/GO e São Paulo/SP.

Times: "Time Alpha Teste" e "Time Beta Teste".

#### C) Listas fixas no código-fonte (genéricas)

| Onde | Departamentos | Uso |
|---|---|---|
| `src/components/admissoes/NovaAdmissaoDialog.tsx:38-49` | Administrativo, Comercial, Contabilidade, Financeiro, Jurídico, Marketing, Operações, RH, TI, Outro | opções do formulário de nova admissão. É texto fixo e não lê a tabela `departamentos`. |
| `supabase/migrations/20260817010000_p4_072_materialized_views_dashboards.sql:119-125` | Administrativo, Comercial, Operações, RH, Financeiro, Tecnologia, Produção | contagem por departamento no dashboard |
| `src/components/recrutamento/vagasComum.ts:36-74` | Tecnologia, Recursos Humanos, Administrativo, Comercial, Dados | vagas de exemplo |
| `src/pages/NineBoxPreviewPage.tsx:64` | Departamento Pessoal | rótulo do preview |

#### D) Seeds e mocks com cargo → departamento (fictícios)

| Fonte | Cargo → Departamento |
|---|---|
| `supabase/migrations/20260730000000_seed_admissao_onboarding_desligamento_avaliacao.sql:243-285`: admissões fictícias com e-mail `@promobrindes.com.br` e CPFs sequenciais; só cargo e departamento foram reproduzidos | Analista de Marketing → Marketing (2×); Assistente Administrativo → Administrativo; Analista de RH → Recursos Humanos; Analista de Vendas → Comercial; Analista Financeiro → Financeiro; Analista de TI → Tecnologia; Assistente de Logística → Operações |
| mesmo arquivo, linhas 103-109 (modelos de onboarding) | Onboarding Analista/Assistente; Administrativo; Financeiro/Contábil; Tecnologia (TI). Responsáveis: rh, gestor, ti, juridico, compliance |
| `supabase/migrations/20260509152204_b3bfb6df-…sql:3-6` | Desenvolvedor Frontend → TI; Analista de RH → RH; Gerente de Vendas → Comercial |
| `src/components/avaliacao/nineBoxMock.ts:83-210` (mock do 9-box) | Analista de BI → Dados; Gerente Comercial → Comercial; Designer de Produto → Produto; Desenvolvedor Backend → Tecnologia; Coordenadora de Projetos → PMO; Especialista Fiscal → Financeiro; Analista de Marketing → Marketing; Assistente Administrativo → Operações; Analista de RH → Recursos Humanos; Supervisor de Logística → Logística; Analista de Suporte → Infraestrutura; Vendedor → Comercial; Auxiliar Administrativo → Administrativo; Técnico de Campo → Operações; Auxiliar de Produção → Produção |
| `supabase/seeds/departamentos_seed.sql:4-8`, `supabase/seeds/cargos_seed.sql:4-8` | Placeholders vazios: só `id` e `created_at`, sem nome |
| `supabase/migrations/20260728192830_78f86869-…sql:9-19` | Não cria nomes: gera `cargos` a partir dos textos distintos de `colaboradores.cargo` por empresa e preenche `cargo_id`. O gatilho `fn_colaborador_sync_cargo_texto` mantém texto e id em sincronia (referência em `20260728220443_…sql:107`). |

#### E) Caminho previsto para importar o real: sync Bitrix24

Fonte: `supabase/functions/sincronizar-bitrix/index.ts`.
- `department.get` → upsert em `departamentos` (linha 126).
- `user.get?ACTIVE=true` → upsert em `colaboradores`, com `matricula = BX-<ID>` e departamento em texto `'Bitrix Sync'` ou `'Geral'` (linhas 158-172).
- O cargo sai de `WORK_POSITION`, que vira linha em `cargos` (linhas 187-199).

Limites:
- O departamento do colaborador **não é ligado ao departamento real**: fica o texto fixo "Bitrix Sync".
- Nunca rodou: `bitrix24_config` = 0 e `bitrix24_sync_logs` = 0 em 01/12.

---

## 4. Ciclo de vida e estados

O ciclo do colaborador, como o código o modela:

1. **Recrutamento** [PARCIAL]: vaga (`VAGA_STATUS`) → candidato no pipeline Triagem → Entrevista → Teste Técnico → Proposta → Contratado.
   - O plano do servidor quer mais etapas: consulta de SPC/Serasa e de processos judiciais por API, testes de fit cultural, técnico, emocional, ágil e lógico (`32_Pipeline - Recrutamento e Seleção.xlsx`).
   - Essas etapas extras **não existem** no código: [PLANEJADO].
2. **Admissão** [PARCIAL]: kanban Solicitação → Documentos → Validação → Exame → Contrato → Pendente → Assinatura → eSocial → Concluída/Cancelada.
   - O candidato envia documentos pelo portal público `/contratacao` (edge `admissao-publica`).
   - O contrato é assinado por link (`/assinar-contrato/:token`).
   - O pipeline do servidor (`31_Pipeline - Contratação.xlsx`) prevê etapas fora do código, todas [PLANEJADO]:
     - cadastro no Bitrix24;
     - pedido de documentos por WhatsApp com Typebot;
     - pasta no Drive;
     - envio do termo à contabilidade;
     - criação de usuários e senhas, uniformes e EPIs, registro de ponto e acesso.
3. **Onboarding** [PARCIAL]: modelos de tarefas por cargo.
   - O plano do servidor (`33_Pipeline - OnBoarding.xlsx`) inclui aulas (Quem Somos, Organograma, Regimento, Ferramentas), senhas, uniformes e presentes, e apresentação aos coordenadores.
   - O kit de brindes do onboarding liga-se a `/promo-brindes/vinculos`.
4. **Vida ativa** (`status_colaborador` = ativo):
   - ponto: batida → registro diário → período aberto/fechado/processado → espelho assinado;
   - férias: período aquisitivo em_aquisicao → adquirido → vencido/gozado/pago; programação rascunho → sugerido_gestor → aprovado_gestor → aprovado_rh → convertido;
   - afastamentos;
   - movimentações (cargo, salário, lotação);
   - avaliação (ciclo → 9-box → PDI);
   - treinamentos;
   - medidas disciplinares;
   - premiações.
5. **Folha mensal** [PARCIAL]: rascunho → calculada → fechada → paga (reabertura existe). Depois vêm holerite (distribuição enfileirado → enviado/falhou), guias e eSocial, ambos simulados.
6. **Desligamento** [PARCIAL]:
   - etapas: iniciado → comunicação → documentação → cálculo da rescisão → pagamento → homologação (rh → financeiro → jurídico → colaborador) → eSocial → devolução de equipamentos → revogação de acessos → concluído;
   - status em 13 valores;
   - a revogação de acessos nos **outros sistemas** não está integrada: não há saída para Bitrix, Zapp etc. NÃO VERIFICADO além do grep.

---

## 5. Perfis e papéis

| Papel (`app_role`) | O que pode (matriz `permissions`) | Usuários em produção |
|---|---|---|
| admin | Tudo em colaboradores, admissões, desligamentos, folha e usuários; leitura da auditoria. Rotas `/admin/*` e `/configuracoes` exigem MFA AAL2. | 6 em 17/11 |
| rh | Criar, ler e alterar colaboradores, admissões e desligamentos; ler folha e auditoria | 1 em 17/11 |
| gestor | Ler e alterar colaboradores e admissões; ler desligamentos, folha e auditoria | 1 em 17/11 |
| user (colaborador) | Leitura básica e o próprio portal (`/portal`) | 2 em 17/11 |
| supervisor, coordenador | Criados para configurar o ponto (memória `~/Acervo-IA/memorias-claude/Adm01/areas/departamento-pessoal-v3.md`) | 0 |

Fonte da matriz: `supabase/migrations/20261117190000_permissions_matriz_seed.sql`.

Observações:
- `user_roles` tinha 12 linhas em 01/12.
- `decisoes-e-gaps` (QA-310) registra 9 usuários rh/admin e 1 com TOTP: MFA quase não ativado.
- A segregação por empresa é feita por `user_empresas` + `empresa_id` no `external-db-bridge`.

---

## 6. Integrações

### 6.1 Entradas (o DP recebe)

| De onde | Como | Etiqueta | Evidência |
|---|---|---|---|
| Bitrix24 | `sincronizar-bitrix` puxa departamentos, usuários e cargos | [PARCIAL]: nunca configurado (0 linhas) | §3.5-E |
| Relógio Henry / Ponto AtecSoft (Firebird) | Coletor Windows (1 por unidade) → `ingest-ponto-rep` → staging `ponto_rep_*` → `batidas_ponto` | [PARCIAL]: a função existe e está publicada, mas `ponto_rep_lotes` = 0 e `ponto_rep_dispositivos` = 0. Plano: 61 de 120 etapas marcadas `[x]`. | `docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md`; `supabase/functions/ingest-ponto-rep/index.ts` |
| Arquivos AFDT/ACJEF/AEJ | Upload manual (`parse-afdt`) | [PARCIAL] | `src/components/ponto/ImportarAFDTDialog.tsx` |
| Candidato | Portal público `/contratacao` | [PARCIAL] | rotas |
| gov.br | SSO OAuth | [PARCIAL]: código real; uso NÃO VERIFICADO | `supabase/functions/auth-gov-br` |
| BrasilAPI, ViaCEP | CEP e CNPJ | [REAL] (HTTP real) | `consultarCEP`, `consultarCNPJ` |
| Webhook genérico de entrada | `webhook`, com HMAC | [PARCIAL]: sem emissor conhecido | `supabase/functions/webhook` |

### 6.2 Saídas: o DP fornece colaboradores, cargos e departamentos aos outros sistemas?

**Resposta: NÃO. Nenhum sistema consome o DP hoje.** As evidências:
- Busca por `frjbfeamybqsejlvmqbl`, `Departamento_Pessoal`, `departamento.pessoal`, `DP_SUPABASE`, `SUPABASE_DP`, `DP_API`, `dp_v3` e `departamento_pessoal` em Promo_Champions_V2.1, Task_Gifts_V2, Visao_V2, Zapp_Web_V2/V3, Hello_V3, Fuxico_V2, Sentinela_V2, Fator_X_V2, Promo_Gifts_V4, Promo_Finance_V2, Singu_V2 e outros: **nenhuma conexão** (06/12).
- **SSO**: não existe. Cada sistema tem o próprio Supabase Auth.
- **API pública**: não existe endpoint de leitura de colaboradores para terceiros.
- **Webhooks de saída**: `disparo-webhooks` envia eventos como `colaborador.criado` com HMAC para URLs em `webhooks_config` (`supabase/functions/disparo-webhooks/index.ts:2-41`).
  - **Ninguém assina**: `webhooks_config` tem 0 linhas.
  - Nenhuma tela ou gatilho chama a função; a única referência é um comentário em `src/services/integracaoService.ts:76`.
  - Etiqueta: [PARCIAL], infraestrutura pronta e sem uso.
- **Tabelas paralelas** nos outros sistemas:
  - Task Gifts: `departments` própria, com seed Tecnologia/Vendas/Marketing/RH (`Task_Gifts_V2/supabase/migrations/20251212193329_…sql:117-121`);
  - Sentinela: `employees` própria (`Sentinela_V2/supabase/migrations/20251218135239_…sql:2`);
  - Hello V3: lê usuários direto do Bitrix (`Hello_V3/supabase/functions/bitrix-api/index.ts`).
- **Decisão do dono registrada**: "colaborador e cargo vêm de `Departamento_Pessoal_V3`; o Fator X espelha por rotina, nunca cria cadastro próprio" (`Fator_X_V2/AGENTS.md:122-126`). Etiqueta: [PLANEJADO], a rotina não existe.
- **Acidente**: migrations do DP foram aplicadas por engano no Zapp V3 e depois revertidas (`Zapp_Web_V3/supabase/migrations/20260831124500_rollback_departamento_pessoal_contamination.sql`).

### 6.3 Saídas para fora da empresa

| Destino | Etiqueta | Evidência |
|---|---|---|
| eSocial, FGTS Digital, DCTFWeb | [PARCIAL]: simulados (`ESOCIAL_SIMULATE`); `esocial_eventos` = 0 | `ESTADO_ATUAL.md`; edges |
| CNAB e PIX em lote | [PARCIAL]: simulados e sem chamador | `edges.json` |
| E-mail (Resend) | [PARCIAL]: código real | `alertas-dp`, `enviar-email-admissao`, `enviar-relatorio` |
| WhatsApp (Evolution API) | [REAL]: 32 logs de mensagens em 01/12 | `whatsapp-send`; backup |
| Slack (alerta de folha), Metabase (BI embutido), Sentry | [PARCIAL] | `folha-metrics`, `metabase-embed` |
| Contabilidade (layout Domínio/Rubi/AFD) | [PLANEJADO] | plano do ponto, Fase de exportação |
| AtecSoft (escrita de lançamentos, mão dupla) | [PLANEJADO] | plano do ponto, decisão D1 e Fase 9 |
| CAGED, RAIS | inexistentes | `ESTADO_ATUAL.md` |

---

## 7. Linha do tempo no processo da empresa

Onde o DP entra no dia a dia da Promo, se fosse usado como planejado:

| Momento | Gatilho | DP V3 faz | Outros sistemas |
|---|---|---|---|
| Abertura de vaga | Coordenador pede vaga | `/recrutamento` (vaga com cargo, CBO, nível Jr/Pl/Sr) | Bitrix (agente de recrutamento por WhatsApp, só plano) |
| Contratação | Candidato aprovado | `/admissoes`, `/contratacao`, contrato, exame, eSocial | Contabilidade recebe o termo; deveria criar usuário no Bitrix, Zapp etc. (não integrado) |
| Primeiro dia | Admissão concluída | `/onboarding`, kit de brindes, regimento | — |
| Diário | Batida no relógio Henry | `ingest-ponto-rep` → espelho | AtecSoft continua como registro legal |
| Mensal | Fechamento do ponto | espelho assinado → folha → holerite → guias | Contabilidade apura; Promo Finance recebe o total (digitação) |
| Anual | Período aquisitivo | programação de férias, avaliação, PCS | — |
| Saída | Pedido ou demissão | `/desligamentos` → rescisão → homologação → revogação de acessos | Deveria revogar acesso nos outros sistemas (não integrado) |
| Remuneração variável | Campanhas e metas | `/premiacoes` | Task Gifts e Champions têm metas e pontuação próprias, sem ligação com o DP |

Rotina diária do Comercial definida no servidor (`09_Rotina - Departamento Pessoal - 2026.xlsx`):
- 07:45 vídeo motivacional com coordenadores;
- 08:00 análise de vendas;
- 08:30 alinhamento com Compras, Logística e Gravação e 1:1 do time comercial;
- 09:00 follow-up e 1h30 de prospecção.

É processo de gestão, não funcionalidade do DP. Fica registrado como insumo de fluxo.

---

## 8. Planejado e lacunas

| Item | Situação | Fonte |
|---|---|---|
| Uso real (cadastrar os colaboradores reais de RV e SP) | Não feito: 16 colaboradores, estrutura fictícia | backup 01/12; plano do ponto, etapa 17 |
| Ponto Henry/AtecSoft automático, de mão dupla | 61 de 120 etapas `[x]`; 0 lotes recebidos | `docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md` |
| Organograma real em `departamentos` + `cargos` com vínculo e gestor | Inexistente | §3.5 |
| `NovaAdmissaoDialog` usa lista fixa de departamentos em vez da tabela | Lacuna de código | `src/components/admissoes/NovaAdmissaoDialog.tsx:38-49` |
| Cargo sem `departamento_id`; cargo "Diretor Presidente" duplicado | Lacuna de dado | backup 01/12 |
| Fornecer colaborador/cargo aos outros sistemas (Fator X, Task Gifts, Champions…) | Só decisão do Fator X | `Fator_X_V2/AGENTS.md:122-126` |
| Revogar acessos nos outros sistemas ao desligar | Inexistente | grep |
| eSocial, FGTS, DCTFWeb, CNAB, PIX reais | Simulados | `ESTADO_ATUAL.md` |
| Dois motores de INSS divergentes | Aberto (agosto); NÃO VERIFICADO se já foi resolvido | `ESTADO_ATUAL.md` |
| Módulos do People Hub e do My Place que faltam (1:1, sucessão, plano de carreira, reconhecimento, reserva de salas, patrimônio, chamados, banco de ideias, FAQ) | Não portados | dossiê `People_Hub_V2.md` |
| Histórico de RH no Convenia (se houver) | Decidido em 08/12/2026 (DD-132): o DP confirma se a conta existe antes de qualquer migração; a memória do acervo diz que o RH no Bitrix substituiu o Convenia. Se houver conta com histórico, a migração pode usar a API pública do Convenia (até 50 requisições por minuto, 1.000 registros por página: ativos e desligados, histórico salarial, dependentes, férias, afastamentos, benefícios); a folha não sai pela API e viria por relatório. NÃO VERIFICADO se a conta existe (C9, v1.6) | C9-A-16 (`fontes/C9-A.md`) |
| Relatórios pré-definidos do RH (custo provisionado, idade por cargo/departamento, turnover, custo de reposição, aniversários, tempo de casa, férias vencidas, cargos e CBOs, custo por departamento…) | Parcial em `/relatorios` e `/indicadores-pessoal`; cobertura item a item NÃO VERIFICADA | `12_00 - Relatórios - Pré-Definidos - RH.xlsx` |
| KPIs de RH (tempo de contratação, índice de aprovação na entrevista técnica) | NÃO VERIFICADO no código | `13_KPIs - RH - Gestão de Pessoas.xlsx` |
| Portal do colaborador com pontuação do Task Gifts, período de férias, holerite, ponto e metas | `/portal` cobre férias, holerite e ponto; **pontuação do Task Gifts não existe** | `04_Portal do Colaborador - Bitrix24.xlsx` |
| CI da `main` vermelha (5 workflows) | Aberto | issues #1031, #937, #926, #925, #768 |

---

## 9. Equivalente Bitrix24

| DP V3 | Bitrix24 (módulo RH/"Empresa") | Observação |
|---|---|---|
| `departamentos` + organograma | Estrutura da empresa (`department.*`) | Fonte que o `sincronizar-bitrix` lê |
| `colaboradores` | Usuários/Funcionários (`user.*`, `WORK_POSITION`) | O Bitrix não tem entidade "cargo", só texto |
| Ponto (`batidas_ponto`) | Controle de Tempo, Timeman (`timeman.*`) | Plano antigo: n8n + RPA → Bitrix Timeman (`10_Controle - Ponto.xlsx`). O campo `colaboradores.timeman_*` é resquício. |
| Férias e afastamentos | Gráfico de Ausências | — |
| Portal `/portal`, comunicados | Feed / Intranet | `04_Portal do Colaborador - Bitrix24.xlsx` |
| Recrutamento | CRM/SPA de recrutamento + bot WhatsApp | skill `recruitment-bot-pattern` |
| Onboarding e workflows | BizProc / Smart Process | — |

Direção da casa: o Bitrix24 vai sair e os sistemas devem conversar entre si (`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`). Isso torna o DP V3 o candidato natural a **fonte única de pessoas**. Hoje ele não cumpre esse papel (§6.2).

---

## 10. Fontes

Repositório `~/projetos/Departamento_Pessoal_V3` (`main` `debdb838d1`, 06/12/2026):
- `AGENTS.md`, `ESTADO_ATUAL.md` (16/08/2026), `docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md`
- `inventario/estado/rotas.json` (05/12), `inventario/estado/edges.json` (23/11), `inventario/estado/banco.json` (23/11)
- `src/integrations/supabase/types.ts`, `src/constants/workflow-status.ts`, `src/services/rescisaoService.ts:25`
- `src/components/recrutamento/pipelineEtapas.ts:26-36`, `src/components/admissoes/kanbanComum.ts:219-282`, `src/components/admissoes/NovaAdmissaoDialog.tsx:38-49`
- `src/components/avaliacao/nineBoxMock.ts:83-210`, `src/components/recrutamento/vagasComum.ts:36-74`, `src/pages/NineBoxPreviewPage.tsx:64`
- `supabase/functions/*` (71), `supabase/config.toml`
- Migrations:
  - `supabase/migrations/20261117190000_permissions_matriz_seed.sql`
  - `20260730000000_seed_admissao_onboarding_desligamento_avaliacao.sql`
  - `20260509152204_b3bfb6df-…sql`
  - `20260728192830_78f86869-…sql`
  - `20260817010000_p4_072_materialized_views_dashboards.sql`
- Seeds: `supabase/seeds/departamentos_seed.sql`, `cargos_seed.sql`

Backup local do Supabase (somente leitura, contagens e nomes de departamento/cargo):
- `~/projetos/Departamento_Pessoal_V3 - Supabase/Departamento_Pessoal_V3_backup_2026-12-01/` (LEIA-ME, `funcoes_publicadas/`, `banco/dados/`)

Servidor (cópias em `~/projetos/_tmp/claude/manual/ps/copias/dp/srv/`):
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\LEIA-ME.txt`
- PCS 2026 (11 arquivos), `PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`
- Pipelines: Contratação, Recrutamento e Seleção, OnBoarding, Desligamento, Férias, Avaliação, Ideias. As quatro últimas só têm cabeçalho.
- `Rotina - Departamento Pessoal - 2026.xlsx`, `Controle - Ponto.xlsx`, `Portal do Colaborador - Bitrix24.xlsx`
- `Relatórios - Pré-Definidos - RH.xlsx`, `KPIs - RH`, Modelagem DP/RH (lista de concorrentes: Convenia, Gupy, Sólides, Factorial, Qulture…)
- Descrições de cargo (pdf/docx)

Outros repositórios:
- `Fator_X_V2/AGENTS.md:122-126`, `Fator_X_V2/docs/agentes/regras-dominio.md:20-33`
- `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61`
- `Task_Gifts_V2/supabase/migrations/20251212193329_…sql`, `Sentinela_V2/supabase/migrations/20251218135239_…sql`
- `Hello_V3/supabase/functions/bitrix-api/index.ts`
- `Zapp_Web_V3/supabase/migrations/20260831124500_rollback_departamento_pessoal_contamination.sql`

Acervo:
- `~/Acervo-IA/sistemas/departamento-pessoal/LEIAME.md`
- `~/Acervo-IA/memorias-claude/Adm01/areas/departamento-pessoal-v3.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`
- `~/Acervo-IA/conversas/claude/Ti01/2026-11/2026-11-24_juntar-projetos-github_65511c53.md`

**NÃO VERIFICADO** (resumo):
- deploy das funções depois de 01/12, com o workflow #768 vermelho;
- uso real por pessoas; não há log de acesso lido;
- quais telas funcionam de ponta a ponta em 12/2026; o placar de telas é de agosto;
- conteúdo dos organogramas reais, não abertos por regra do dono;
- se os dois motores de INSS foram unificados;
- se o login gov.br funciona em produção.
