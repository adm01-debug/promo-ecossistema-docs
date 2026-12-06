# Dossiê — Tributus (Motor Tributário)

> Levantamento somente leitura em 2026-12-06.
> **Achado principal:** o Tributus **não virou sistema separado**. O que foi planejado como "Tributus / Motor Tributário"
> está **implementado dentro do Promo Finance V2** como o módulo **Tributário** (rotas `/tributario/*`). Para o detalhe
> técnico completo, ver o dossiê do Promo Finance; aqui fica o mapa da ideia → onde ela vive hoje.

## 1. Identidade
| Item | Valor | Evidência |
|---|---|---|
| Nome do plano | TRIBUTUS - SISTEMA / "Motor Tributário" (SaaS de decisão de regime tributário) | `~/Acervo-IA/projetos-claude/Ti01/TRIBUTUS - SISTEMA/PROJETO.md` |
| Repositório próprio | **não existe** (nenhum repo `tribut*` em `adm01-debug`; nenhum clone em `~/projetos`) | `gh repo list adm01-debug` |
| Onde está o código | `~/projetos/Promo_Finance_V2` (main `1a48b2d38`, 2026-12-04) — módulo tributário | `src/routes/tributarioRoutes.tsx`, `src/routes/tributarioPages.ts` |
| Supabase | o do Promo Finance: `bwwbeyolnnzppeuhgkcd` | `~/projetos/Promo_Finance_V2/AGENTS.md:22` |
| Servidor | não há pasta "Tributus" em `40 - SISTEMAS` | listagem `ps/hub-ls.ps1` |
| Departamento | Financeiro / Fiscal (dono e contador) | plano: "PDF profissional entregável ao contador/sócio" (`Motor_Tributario_20_Etapas_Lovable.md:4030`) |

## 2. Papel no ecossistema
Ferramenta de **planejamento e apuração tributária da empresa** (não do pedido): simula Simples × Presumido × Real,
recomenda regime, aponta oportunidades de elisão, projeta a Reforma Tributária (IBS/CBS), e no Finance ganhou também
apuração (ICMS-ST/DIFAL, PIS/COFINS, IRPJ/CSLL, DARF, SPED, PER/DCOMP, NF-e recebidas/Sefaz).
**Não é responsabilidade dele:** emitir NF de venda do pedido nem calcular imposto item a item no orçamento (isso é
Financeiro/Bling e, no orçamento, Gifts) — NÃO VERIFICADO se o orçamento do Gifts consulta este motor.

## 3. Planejado (acervo, abr/2026) — 20 etapas
`Motor_Tributario_20_Etapas_Lovable.md:19-48`: Fase 1 Fundação (scaffold, seed fiscal Simples/Presumido/NCMs de brindes,
login + onboarding com CNPJá, CRUD "Minha Empresa"); Fase 2 Motor (RBT12, Fator R, `simular_simples`,
`simular_presumido`, `simular_real` com créditos PIS/COFINS Tema 779); Fase 3 Decisão (`decidir_regime`, telas de
simulação, recomendação, faturamento/folha com CSV, dashboard); Fase 4 Elisão e Reforma (9 estratégias, impacto
2026-2033, PF vinculada Lei 15.270/2025); Fase 5 (alertas; PDF + integração Bitrix24).
Arquitetura prevista: "Schema `tributario` isolado para não conflitar com o zapp-web" (`:66-68`) — ou seja, nasceu
pensado para o Supabase do Zapp; acabou no do Finance.

## 4. O que existe hoje (no Promo Finance V2)
Rotas [REAL no código; uso em produção NÃO VERIFICADO] — `src/routes/tributarioRoutes.tsx:48-344` e
`src/routes/reformaTributariaRoutes.tsx:31-39`:
`/tributario`, `/tributario/dashboard`, `/consulta-rapida`, `/simulacao-regimes`, `/historico-financeiro`,
`/oportunidades-elisao`, `/catalogos-fiscais`, `/arquitetura`, `/auditoria-overlay`, `/recomendacao`, `/pf-vinculada`,
`/onboarding`, `/certificados-digitais`, `/nfe-recebidas`, `/sefaz-observabilidade`, `/calculadora`, `/conciliacao`,
`/incentivos`, `/auditoria`, `/comparativo`, `/importacao-xml`, `/sped`, `/relatorios-contabeis`, `/per-dcomp`,
`/retencoes`, `/fechamento-mensal`, `/glossario`, `/monofasico`, `/folha-encargos`, `/icms-st`, `/ipi-iss`,
`/pis-cofins`, `/irpj-csll`, `/darf`, `/obrigacoes`, `/comparativo-conformidade`, `/preferencias-digest`,
`/observabilidade-digest`, `/projecao-reforma`, `/split-payment` (todas com prefixo `/tributario`).

Edge functions do domínio (`supabase/functions/`): `cnpja-lookup`, `consulta-tributaria`, `copilot-tributario`,
`decidir-regime`, `enviar-bitrix24-tributario`, `enviar-relatorios-tributarios-agendados`,
`executar-fechamento-tributario`, `gerar-alertas-tributarios`, `gerar-dre-tributaria`, `gerar-heatmap-tributario`,
`gerar-pdf-tributario`, `prever-carga-tributaria`, `projecao-reforma`, `reprocessar-creditos-ibscbs`,
`simular-presumido`, `simular-real`, `simular-simples`, `verificar-conformidade-fiscal`.
Migrations do domínio: `20261121093000_reconciliar_validar_catalogos_tributarios.sql`,
`20261122022000_creditos_origem_efeito_tributario.sql`, `20261126122000_cron_tributarios_alertas_relatorios.sql`,
`20261130044500_trilha_auditoria_tributaria.sql`; tabela `alertas_tributarios` (citada em
`20261102000000_registrar_grupo_b_rls_cross_tenant.sql:223`).

## 5. Lacunas conhecidas
- **Motor duplicado**: cálculo no navegador (`src/lib/tributario/shared-logic.ts`) e na edge
  (`supabase/functions/_shared/tributario-logic.ts`) sem fonte única; as edges `simular-simples`, `simular-presumido`,
  `simular-real` e `projecao-reforma` **não são chamadas** pela tela — [PARCIAL]
  (`~/projetos/Promo_Finance_V2/docs/AUDITORIA_PLANEJADO_X_EXECUTADO_2026-10-12.md:515`).
- Integração Bitrix24 (`enviar-bitrix24-tributario`) contradiz a meta de aposentar o Bitrix — NÃO VERIFICADO o que envia.
- Memória do acervo diz "10/10 roadmap completed" (abr/2026) em ambiente do Claude.ai (`/mnt/user-data/outputs/`) —
  aquele código não é o mesmo do Finance; não há prova de que foi importado.

## 6. Equivalente no Bitrix24
Nenhum.

## 7. Fontes
- `~/Acervo-IA/sistemas/tributus/LEIAME.md`; `~/Acervo-IA/projetos-claude/Ti01/TRIBUTUS - SISTEMA/{PROJETO.md,docs/Motor_Tributario_20_Etapas_Lovable.md}`;
  `~/Acervo-IA/memorias-claude/Ti01/projects/TRIBUTUS - SISTEMA/overview.md`.
- `~/projetos/Promo_Finance_V2/src/routes/{tributarioRoutes.tsx,tributarioPages.ts,reformaTributariaRoutes.tsx}`, `supabase/functions/`, `supabase/migrations/`, `docs/AUDITORIA_PLANEJADO_X_EXECUTADO_2026-10-12.md`, `AGENTS.md`.
