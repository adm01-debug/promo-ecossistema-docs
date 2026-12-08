# C7-B — Projetos Ti01 com nome de sistema (nunca abertos), fatia B

- **Fatia:** B (ids `C7-B-NN`). 29 projetos da conta Ti01 em `~/Acervo-IA/projetos-claude/Ti01/`.
- **Data:** 08/12/2026.
- **Modo:** só leitura. Nada alterado fora deste arquivo.
- **Como comparei:** `grep` de nomes, tabelas, números e termos contra o manual (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`, `sistemas/`, `capitulos/`, `anexos/`), os achados COB-C1..C6 (`fontes/COB-C*`, `c5-partes/`) e as análises de conversas (`fontes/conversas/`). Não repeti achado já registrado.

> Nota de escopo: a COB-C5 (parte `c5-partes/H8.md`) já leu os 7 projetos da **linha Zapp** (ZAPP WEB, ZAPP WEB - DEPLOY - CORREÇÕES, ZAPP WEB - V2 - REFATORAR, ZAPP WEB V2 - INSTALAÇÃO/MELHORIAS/RAIO X/REDESIGN, ZAPP WEB V3 - CORREÇÕES) e os 4 de LOGGI FLOW V2 - MIGRATIONS, arquivo por arquivo. Reli por estrutura só para achar fato de negócio novo; o que achei está nos ids abaixo. Os demais projetos da fatia (SINGU, HELLO, MATCH, MULTIPLIXE, SENTINELA, LOGGI, ESTOKI, TASK GIFTS, FAST GRAVA, MY PLACE, FINANCE HUB, Bitrix, Bitrix24, GITHUB - PROMO BRINDES, Painel Financeiro, Painel Financeiro e Compras, QDRANT, API - EVOLUTION API, MCPs de Match e Sentinela) não tinham sido lidos arquivo a arquivo; foram lidos agora.

---

## 1. Tabela-resumo

| Métrica | Valor |
|---|---|
| Arquivos na fatia (29 pastas) | 146 |
| Lidos inteiros | PROJETO.md das 29 pastas (29) + 6 docs de negócio (Hello resumo/levantamento, QDRANT onboarding resumo, Fast funcionalidades-sumário, Match spec-cabeçalho, Painel Financeiro memórias) |
| Lidos por estrutura/busca | ~91 docs técnicos (auditorias `.md`/`.html`, planos de etapas, specs de edge function, `.sql`, `.ts`, `.json`, `.jsx`, `.yml`, `.mermaid`) |
| Duplicatas (md5 idêntico) | 20 cópias em 18 conjuntos (ver §1.1) — não relidas |
| Excluídos | 0 abertos indevidamente. **Segredos (não copiados):** `LOGGI FLOW V2 - MIGRATIONS/PROJETO.md`, `API - EVOLUTION API/PROJETO.md`, `MCP - SUPABASE - LOVABLE CLOUD - MATCH_V2/PROJETO.md` e `...- SENTINELA_V2/PROJETO.md` trazem credenciais em texto aberto (`service_role`, `ACCESS_KEY`, chave da Evolution, anon JWT, chave do Google AI). Já cobertos por FA-04 e pela lista de segredos do §9.3 da Cobertura das Fontes |

### 1.1 Duplicatas (md5) — não relidas
FINANCE HUB `GUIA_RAPIDO_USO` (2); QDRANT `Bitrix24 Workflows Technical Documentation...` (3) e `BASE_CONHECIMENTO_RAG_PROMOBRINDES.json` (2); API - EVOLUTION API `fator_x_audit.html` (2), `evolution_webhook_function.ts` (2), `evolution_webhook_function_v3.ts` (2), `RESUMO_EXECUTIVO.md` (2), `HANDOFF_PROMO_BRINDES_EVOLUTION_CRM.md` (2), `Evolution_API_Analise_Completa.html` (3), `Evolution_API_Analise_Completa.md` (2), `database.types.ts` (2); ZAPP WEB `STRESS_TEST_EXAUSTIVO_RELATORIO.md` (2), `ZAPP-WEB_ARQUITETURA-HISTORICO-MENSAGENS_PLANO.md` (2), `ZAPP-WEB_MEGA-ANALISE_EXAUSTIVA_2026-04-11.md` (2); ZAPP WEB V2 - MELHORIAS `PLANO_ZAPP_WEB_V2_100_ETAPAS.md` (2); SINGU `HANDOFF_SINGU_CRM_2026-04-12.md` (2) e `LOVABLE_FUNCOES_REFERENCIA.md` (2); LOGGI `FUNCIONALIDADES-COMPLETAS-LOGGI-FLOW.md` (2).

---

## 2. Lista arquivo a arquivo (resumo por pasta)

- **SINGU/** (PROJETO.md + 6 docs) → PROJETO.md e HANDOFF lidos inteiros; LOVABLE_HANDOFF/FUNCOES por estrutura. Achado: nada novo além do já coberto (Singu V2 tem dossiê e FA-05; os ~1.275 funções/176 tabelas e 25 módulos do CRM confirmam o dossiê). Sem id.
- **HELLO/** (PROJETO.md + 5 docs) → PROJETO.md, RESUMO_VISUAL e LEVANTAMENTO lidos inteiros; auditorias por estrutura. **C7-B-01**.
- **MATCH/** (PROJETO.md + 3 docs) → spec e auditorias por estrutura. Já coberto (dossiê Match + DD-09); sem id.
- **MULTIPLIXE/** (PROJETO.md + 2 docs) → por estrutura. Já coberto (dossiê Multiplixe_V2, COB-C4 M01); sem id.
- **SENTINELA/** (PROJETO.md + 3 docs) → por estrutura. Já coberto (dossiê Sentinela_V2); sem id.
- **LOGGI/** (PROJETO.md + 4 docs) → por estrutura. Já coberto (dossiê Loggi_Flow_V2, K4); sem id.
- **LOGGI FLOW V2 - MIGRATIONS/** (PROJETO.md + 3) → já lido pela COB-C5/H8. Relido por estrutura. **C7-B-04**.
- **ZAPP WEB/** (PROJETO.md + 19 docs) → por estrutura. Confirma dossiê Zapp_Web_V2; sem id novo.
- **ZAPP WEB - DEPLOY/REFATORAR/INSTALAÇÃO/MELHORIAS/RAIO X/REDESIGN, ZAPP WEB V3 - CORREÇÕES** → já lidos pela COB-C5/H8; nada novo. Sem id.
- **ESTOKI/** (PROJETO.md) → inteiro. Gamificação/WMS já no dossiê Estoki_V2; sem id.
- **TASK GIFTS/** (PROJETO.md) → inteiro. Já coberto (dossiê Task_Gifts_V2, LudosPro/Applause); sem id.
- **FAST GRAVA/** (PROJETO.md + 4 docs) → PROJETO.md inteiro, FUNCIONALIDADES por estrutura. OEE/ABC/TPM/SPC/gamificação já no dossiê Fast_Gravacoes_V2; sem id.
- **MY PLACE/** (PROJETO.md + 2 docs) → por estrutura. Já coberto (DD-16 People Hub/My Place → DP V3); sem id.
- **FINANCE HUB/** (PROJETO.md + 5 docs) → PROJETO.md inteiro, relatórios por estrutura. **C7-B-07**.
- **Bitrix/** (PROJETO.md) → inteiro. Entity types / Banco Inter / ciclo 20 s já no manual (Parte 8-B); sem id.
- **Bitrix24/** (PROJETO.md só cabeçalho, 0 doc) → nada novo.
- **GITHUB - PROMO BRINDES/** (PROJETO.md) → inteiro. Monorepo PROMO-HUB abandonado já em ANALISE-K1/K2; sem id.
- **Painel Financeiro/** (PROJETO.md) → inteiro. Já coberto pela ficha "Painel Financeiro da VPS"; confirma schemas e regras. Sem id (ver C7-B-05/06 pela pasta Compras).
- **Painel Financeiro e Compras/** (PROJETO.md) → inteiro. **C7-B-05**, **C7-B-06**.
- **QDRANT - MEMÓRIA RAG.../** (PROJETO.md + 13 docs) → PROJETO.md e PROCESSO_ONBOARDING_RESUMO inteiros; JSONs/scripts/BPT por estrutura. **C7-B-02**, **C7-B-03**.
- **API - EVOLUTION API/** (PROJETO.md + ~37 docs) → PROJETO.md inteiro; auditorias/blueprints/`.ts`/`.sql` por estrutura. Já coberto (Zapp_Web_V2 §11, Evolution API Stack, FA); segredo registrado. Sem id novo.
- **MCP - SUPABASE - LOVABLE CLOUD - MATCH_V2/** e **...- SENTINELA_V2/** (PROJETO.md só) → inteiros. Conteúdo = "manual de recuperação de service_role via migrate-helper"; já é FA-04. Segredo no §9.3. Sem id novo.

---

## 3. Achados

### C7-B-01 — DIVERGÊNCIA HISTÓRICA
**Fato:** o projeto "HELLO" da conta Ti01 (mar/2026, repo `adm01-debug/hello`) **não é** a central telefônica Hello V3 do manual. É um conceito anterior: um **"Sistema de Notificações Omnichannel"** — 395+ funcionalidades, 16 sistemas integrados, **5 canais de entrega**, 850+ usuários e "R$ 63.000/mês de ROI", com centro de notificações, preferências por usuário, priorização e entrega. É o mesmo padrão do "Sistema de Notificações Unificado" que o manual atribui à pasta do Multiplixe — ou seja, o conceito de hub de avisos já teve pelo menos dois nomes (Hello e Multiplixe) antes de a comunicação virar responsabilidade do Zapp.
**Fonte:** `HELLO/docs/RESUMO_VISUAL_FUNCIONALIDADES.md:5-13`; `HELLO/PROJETO.md:13` ("contact center ... AI-powered voice transcription") vs. `HELLO/docs/LEVANTAMENTO_FUNCIONALIDADES_COMPLETO.md` (módulos de notificação).
**Onde entra no manual:** Parte 6, ficha **Hello V3** (linhas 5480–5553), bloco "Divergências entre o desenho-alvo e o código"; e nota cruzada na ficha Multiplixe V2 (linha ~6995, item do "Sistema de Notificações Unificado").
**Texto sugerido:** "DIVERGÊNCIA HISTÓRICA: o nome 'Hello' já designou um **Sistema de Notificações Omnichannel** (16 sistemas, 5 canais, 850+ usuários; `~/Acervo-IA/projetos-claude/Ti01/HELLO/docs/RESUMO_VISUAL_FUNCIONALIDADES.md`, mar/2026), antes de ser redefinido como telefonia (Hello V3). É o mesmo conceito de 'hub de avisos' que aparece na pasta do Multiplixe. Pela DD-03, toda comunicação é do Zapp: o conceito de hub de notificações é legado, não entra no desenho-alvo."

### C7-B-02 — COMPLEMENTO
**Fato:** o processo de **admissão e integração de novo colaborador** foi desenhado em BPMN (HEFLO) e convertido para Bitrix24 BPT. Ele coordena **quatro áreas em paralelo** — RH, Infraestrutura, Telecomunicações e Suporte TI — com passos: RH solicita documentos → espera 5 dias → arquiva → registra no sistema → inscreve em benefícios → em paralelo: Infraestrutura (layout da mesa, montagem de móveis, instalar equipamento), Telecomunicações (configurar telefone, ativar ramal, testar), Suporte TI (desktop, rede/e-mail, acessos) → espera 3 dias de sincronização. É a regra de admissão que o kanban `/admissoes` do DP V3 deveria reproduzir.
**Fonte:** `QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/docs/PROCESSO_ONBOARDING_RESUMO_v2.md:1-55` (origem HEFLO BPMN, 08/12/2025).
**Onde entra no manual:** Parte 6, dossiê **Departamento Pessoal V3** (`sistemas/Departamento_Pessoal_V3.md:100` `/admissoes`); e/ou Parte 4.15 (DP/RH). Complementa a DD-09 (recrutamento) e a aula de integração do vendedor (Multiplixe C14).
**Texto sugerido:** "O processo de admissão desenhado pelo dono (HEFLO→BPT, dez/2025) coordena RH, Infraestrutura, Telecomunicações e Suporte TI em paralelo: RH pede documentos (espera 5 dias) e inscreve em benefícios; Infra monta a mesa e o equipamento; Telecom ativa o ramal; TI entrega desktop, rede, e-mail e acessos; 3 dias de sincronização ao fim. O `/admissoes` do DP V3 herda esse fluxo (fonte: `QDRANT .../PROCESSO_ONBOARDING_RESUMO_v2.md`)."

### C7-B-03 — NOVO
**Fato:** a base de conhecimento RAG "promobrindes_brain" (Qdrant Cloud, cluster "promoclaude", ~18.700 trechos) foi alimentada com a **documentação do Bitrix24 e com os processos BPMN da empresa** (estoque, integrações, bizproc, infraestrutura). O PROJETO.md cita duas iniciativas de IA nomeadas pelo dono que o manual não registra por esse nome: **ARIA** ("assistente comercial de IA") e **Customer 360**. As contagens do Bitrix usadas ali (147 SPAs, 453 pipelines, 6.144+ campos personalizados) são as de nov–dez/2025 — anteriores às contagens vigentes do manual (124 SPAs; Parte 8.5).
**Fonte:** `QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/PROJETO.md:13-21`.
**Onde entra no manual:** Parte 6, dossiê **Cérebro** (`sistemas/Cerebro.md`, geração 1 Qdrant) e Parte 7 (Fator X / assistentes de IA).
**Texto sugerido:** "A geração 1 do Cérebro (Qdrant 'promobrindes_brain') foi alimentada com a documentação do Bitrix24 e os processos BPMN. O PROJETO.md nomeia duas iniciativas de IA — **ARIA** (assistente comercial) e **Customer 360** — provavelmente antecessoras dos agentes do Fator X / copiloto do Champions; confirmar com o dono se continuam ou se foram absorvidas. As contagens de Bitrix citadas (147 SPAs, 453 pipelines) são de 2025 — valem as contagens atuais (Parte 8.5)."

### C7-B-04 — COMPLEMENTO (lição de processo)
**Fato:** a migração do Loggi Flow V2 não foi para a VPS, e sim de um Supabase gerenciado pela Lovable (`hgicfqjayrjurivtygqf`) **para um Supabase Cloud próprio, auto-gerenciado** (`jvfhclubfpxrtrrazrgr`). A auditoria de paridade deu **INCOMPLETA** e registrou duas lições que valem para qualquer migração de banco do ecossistema: (a) **4.501 linhas de `audit_logs` foram apagadas ~1 min após a carga**, causa-raiz não resolvida — risco direto ao princípio de zero perda; (b) o **delta-sync usava `max(created_at)` do destino como marca d'água**, o que pula linhas quando o próprio destino também grava. O destino foi criado a partir do repositório (CLI), não clonado da origem, e divergiu (71 migrations a mais).
**Fonte:** `LOGGI FLOW V2 - MIGRATIONS/PROJETO.md:13-27,42-48` (segredo no mesmo arquivo, não copiado).
**Onde entra no manual:** Parte 2.6 (eliminar duplicação sem perder nada) e Parte 9.4 (plano em ondas / migrações); como critério de pronto de qualquer cartão de migração de banco.
**Texto sugerido:** "Lição da migração do Loggi Flow V2 (ago/2026): toda cópia de banco precisa de conferência de contagem antes e depois — 4.501 linhas de auditoria sumiram 1 min após a carga, sem causa achada; e o delta-sync não pode usar `max(created_at)` do destino como marca d'água quando o destino também grava (pula linhas). Fonte: `LOGGI FLOW V2 - MIGRATIONS/PROJETO.md`."

### C7-B-05 — COMPLEMENTO
**Fato:** sobre o Painel de Compras/Financeiro da VPS, três fatos de negócio novos: (a) a **condição de go-live declarada pelo dono** é "substituir a planilha de pagamentos pelo Painel Compras **só quando ele estiver totalmente funcional**" — é o gatilho para desligar a sincronização por planilha; (b) foi construída uma **automação de competição de vendas** (n8n + mensagem no Bitrix24) para um evento de um dia, apontada como reaproveitável para campanhas futuras; (c) a **exclusão de NF ainda não tem trilha de auditoria** (planejada a tabela `log_exclusao_nf` / `financeiro.log_exclusao_nf`), e falta a guarda anti-bypass que bloqueia o envio de pagamento enquanto houver pedido de alteração de valor pendente (esta já está prevista no manual, linha 4687).
**Fonte:** `Painel Financeiro e Compras/PROJETO.md:15,19,23`.
**Onde entra no manual:** Parte 6 §9, ficha **Painel Financeiro da VPS** (linhas 7774–7789) e **Painéis de Compras e de Cotações da VPS** (linhas 7760–7773); Parte 9.5 (lista de trabalho de Finance/Supply).
**Texto sugerido:** "Go-live do Painel Compras = condição do dono para parar a planilha de pagamentos (só quando o painel estiver 100% funcional). A exclusão de NF ainda não tem log (planejada `financeiro.log_exclusao_nf`); o Finance herda isso. Há uma automação de competição de vendas (n8n+Bitrix) feita para evento de 1 dia, reaproveitável em campanhas (fonte: `Painel Financeiro e Compras/PROJETO.md`)."

### C7-B-06 — COMPLEMENTO
**Fato:** mais uma grafia da razão social da empresa de SP aparece no Painel de Compras: **"Brasil Marcas Indústria e Comércio de Brindes Ltda"** (sem "Importação"), nome fantasia Promo Brindes. Reforça a pendência da DD-17 (grafia oficial NÃO VERIFICADA) — já há pelo menos três grafias nas fontes.
**Fonte:** `Painel Financeiro e Compras/PROJETO.md:13`.
**Onde entra no manual:** Parte 2.3 (linha 399, empresas do grupo) e DD-17 (linha ~10616).
**Texto sugerido:** "Terceira grafia da razão social encontrada: 'Brasil Marcas Indústria e Comércio de Brindes Ltda' (`Painel Financeiro e Compras/PROJETO.md`). A grafia oficial continua NÃO VERIFICADA (DD-17); confirmar no cadastro do Finance."

### C7-B-07 — COMPLEMENTO
**Fato:** "FINANCE HUB" (Ti01, jan/2026) é o **"Finance-Hub v2.0"**, um terceiro código financeiro além do Promo Finance V2 (sistema-alvo) e do Painel Financeiro da VPS (em uso): 297 arquivos, 190 melhorias em 5 ondas, contas a pagar/receber, clientes/fornecedores, formatadores fiscais brasileiros, integração Supabase + Bitrix24. É o módulo "Finance-Hub" do monorepo PROMO-HUB abandonado (listado no `GITHUB - PROMO BRINDES/PROJETO.md` entre os 12 módulos). Não está no desenho-alvo; o financeiro-alvo é o Promo Finance V2.
**Fonte:** `FINANCE HUB/PROJETO.md:17-21`; `GITHUB - PROMO BRINDES/PROJETO.md:15`.
**Onde entra no manual:** Parte 6 §8 (Descontinuados) ou dossiê **Promo Hub** (`sistemas/Promo_Hub.md`), como módulo do monorepo abandonado.
**Texto sugerido:** "Além do Promo Finance V2 (alvo) e do Painel Financeiro da VPS (em uso), existe um terceiro código financeiro parado: o **Finance-Hub v2.0** (Ti01, jan/2026; 297 arquivos), módulo do monorepo PROMO-HUB abandonado. Descontinuado — o financeiro é o Promo Finance V2 (fonte: `FINANCE HUB/PROJETO.md`)."

---

## 4. Arquivos sem achado
SINGU, MATCH, MULTIPLIXE, SENTINELA, LOGGI, toda a linha ZAPP WEB (8 pastas), ESTOKI, TASK GIFTS, FAST GRAVA, MY PLACE, Bitrix, Bitrix24, GITHUB - PROMO BRINDES, API - EVOLUTION API, Painel Financeiro (pasta própria) e os dois MCPs (Match_V2, Sentinela_V2): **nada novo** frente ao manual e às coberturas anteriores — confirmam dossiês já existentes, FA-04/FA-05 ou ficham sistemas já descontinuados.
