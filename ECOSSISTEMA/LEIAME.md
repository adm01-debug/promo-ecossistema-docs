# Manual do Ecossistema Promo Brindes — versão 1.3 (06/12/2026)

**Agentes de IA: comecem por `LEIA-PRIMEIRO-AGENTES-IA.md` e `indice-maquina.json`.**

**Repositório oficial (privado):** `adm01-debug/promo-ecossistema-docs`. A fonte editável fica em `_fonte/capitulos/` e os scripts de montagem em `_fonte/scripts/`; mudanças só por PR.

**Comece por:** `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (documento único, com sumário navegável no início).

| Arquivo / pasta | O que é |
|---|---|
| `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` | O manual inteiro: Partes 1 a 10 + Glossário |
| `capitulos/` | As mesmas Partes em arquivos separados (00 = Parte 1, 02 = Parte 2, 03 = Jornada, 04 = Departamentos, 05 = Colaboradores, A = Catálogo de sistemas, B = Matriz de integrações, C = Contrato de papéis e fronteiras, 08 = Bitrix24, 08b = n8n, 09 = Estado e plano, 10 = Decisões e Glossário) |
| `sistemas/` | Dossiê técnico de cada sistema (32) |
| `anexos/FICHA-TECNICA-DESIGN-FAST.md` | Ficha técnica produto × técnica e integração Design → Fast (DD-37 a DD-39) |
| `anexos/FICHAS-POR-TECNICA.md` | As 79 técnicas de personalização, campo a campo |
| `anexos/COBERTURA-DAS-FONTES.md` | O que foi lido (e o que não foi) para escrever o manual |
| `anexos/REGISTRO-DE-MUDANCAS-1.3.md` | Tudo o que mudou da 1.2 para a 1.3 e por quê |
| `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` | Bitrix24 inteiro (API + telas): 124 SPAs (128 entidades com Lead, Negócio, Orçamento e Fatura), 456 funis pela API (458 na lista das telas, 457 lidos), 170 BizProc, robôs de etapa, herança para os sistemas novos |
| `anexos/TAREFAS-KANBAN-CALENDARIO.md` | Componente comum `promo-tarefas` (DD-88): tarefas, kanban, calendário, 31 regras gatilho→tarefa |
| `anexos/AUTOMACAO-POR-ETAPA.md` | Motor de robôs por etapa, travas que nunca são puladas, 122 robôs por quadro |
| `anexos/GESTAO-DE-ACESSOS.md` | Modelo de acessos no estilo Bitrix, melhorado; DP V3 como fonte única |
| `anexos/PLANO-REPLICACAO-BITRIX.md` | Plano de execução: 228 cartões RB-nnn em 9 ondas |
| `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` | 56 falhas e lacunas (FA-01..56) das conversas com IA |
| `anexos/teste-dialeto-eventos/LEIAME.md` | Teste executável: prova que os dois dialetos de assinatura de evento se recusam |
| `fontes/` | Relatórios-fonte (servidor, Acervo, conversas com IA, n8n 305 fluxos, Bitrix pelas telas, validações) — sem dados crus nem segredos |
| `LEIA-PRIMEIRO-AGENTES-IA.md` · `indice-maquina.json` | Entrada para outros agentes de IA (regras, mapa, códigos, estado da execução) e índice em JSON |
| `anexos/REGISTRO-DE-MUDANCAS-1.2.md` | Tudo o que mudou da 1.1 para a 1.2 e por quê |
| `anexos/REGISTRO-DE-MUDANCAS-1.1.md` | Tudo o que mudou da 1.0 para a 1.1 e por quê |
| `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` | O que o Champions e o Singu mostram no Zapp; histórico de interações do contato no Singu (DD-45, DD-47) |
| `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md` | Regras de pagamento a fornecedor: 50/50, alçada, PIX, homologação, comprovante (DD-43, DD-48) |
| `anexos/AUDITORIA-DUPLICACAO-DADOS.md` | Duplicação de dados tabela por tabela |
| `anexos/BITRIX24-LINHA-DO-TEMPO.md` | O processo como foi desenhado no Bitrix24 |
| `anexos/ORGANOGRAMA.md` | Organograma |
| `versoes/MANUAL-v1.2.md` | Versão 1.2, preservada |
| `versoes/MANUAL-v1.1.md` | Versão 1.1, preservada |
| `versoes/MANUAL-v1.0.md` | Versão 1.0, preservada |

**Critério da 1.1 (dono, 06/12/2026):** nenhum sistema está em produção; o manual avalia o que está **construído**, com 5 marcas:
[CONSTRUÍDO] · [CONSTRUÍDO, SEM TESTE] · [PARCIAL] · [A CONSTRUIR] · [DEFEITO]. Regras de negócio citadas como RN-nn (planejamento de
26/11), decisões como DD-nn (Parte 10) e plano-Dnn (planejamento de 25–26/11).
