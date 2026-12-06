# MUDANÇAS — E10 (v1.2, 06/12/2026)

Arquivos editados (só estes): `capitulos/10-DECISOES-E-GLOSSARIO.md`, `capitulos/00-CAPA-E-VISAO-GERAL.md`, `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/08b-N8N-AUTOMACOES.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md`.

## 1. Aplicado

### Parte 10
- **10.1:** DD-41 a DD-47 como decididas (mensagem do dono, 06/12/2026).
  - DD-41 com [PARCIAL] (rodízio do Singu sem as regras e sem SDR; C5-E3-07, C5-CL-01) e o regulamento de 2025 como complemento (C4-C11).
  - DD-43 escrita com a **correção do dono**: o Compras (Supply) envia o comprovante, uma vez, pelo Zapp; o Finance paga e avisa "pago". FI-15/SU-28 e C5-E1-03 entram como **revogados**. Estado no código: `asaas-proxy/index.ts:732-800` → [A CONSTRUIR]; `approval_rules` do Supply → [PARCIAL]; Singu sem tabela de chave PIX → [A CONSTRUIR].
  - DD-45 supera a DD-14; DD-47 aponta Z-D1 (resolvida), Z-D2 (= DD-51) e Z-D3..Z-D10 (= DD-70..DD-77).
- **10.2:** DD-48 a DD-51 (texto do brief) e DD-52 a DD-87, agrupadas em 5 temas, todas com recomendação:
  - Carteira, vendas e preço: DD-52 (C5-E3-07, C5-CL-01, C6-C-03, C4-S01), DD-53 (C4-C11), DD-54 (C6-C-15), DD-55 (C6-C-04, C4-C02, C2-20, C1-B-09), DD-56 (C5-GS-01, C3-E-05), DD-57 (C5-E1-25, C5-E3-11, C2-08, C1-A-18), DD-58 (C5-ME-21), DD-59 (C1-A-14), DD-60 (C5-CT-11), DD-61 (C5-E1-15).
  - Operação, compras e finanças: DD-62 (C3-C12), DD-63 (C5-E2-12), DD-64 (C5-PL-01), DD-65 (C2-10, C1-A-01), DD-66 (C1-A-06), DD-67 (C5-ME-06), DD-68 (C5-E3-18), DD-69 (C3-F06).
  - Zapp: DD-70 a DD-77 (Z-D3 a Z-D10; DD-75 junta C6-D-09; DD-71 junta C5-ME-21), DD-78 (C5-LG-15, C5-E3-03), DD-79 (C5-ME-21), DD-80 (C4-M01).
  - Pessoas e jurídico: DD-81 (C1-A-21, C1-B-04, C1-C-04), DD-82 (C5-LG-17), DD-83 (C1-C-19, câmera nos banheiros, só como pendência jurídica, sem detalhe).
  - Prazos, fiscal e estrutura: DD-84 (C1-A-11, C1-A-13), DD-85 (C1-C-14), DD-86 (C3-D13), DD-87 (C1-B-11, C2-32).
  - Complementos em linhas existentes: DD-09 (C5-M-03, agente de pré-entrevista), DD-23 (C5-CL-10, Bling só pelo dono; troca de segredos → anexo §9.3), DD-32 (→ DD-55), DD-13 (→ DD-66). DD-14 saiu da 10.2.
- **10.3:** DD-29 aponta a DD-48.
  - Nova **10.3.1 Resolvidos**: LTP × 2% (DD-44; C3-F01), alçada R$ 3.000 (DD-43; C5-E1-02), comprovante (FI-15/SU-28/C5-E1-03 revogados), "carteira inativa" (DD-41), DD-14 → DD-45 com Z-D1 decidida, C5-LG-13, C5-IF-04 e C5-E3-10.
  - Nova **10.3.2 Divergências históricas**: C6-C-01/C6-A-05/C4-C11/C5-CL-02, C4-C08, C5-E1-13, C6-C-09, C3-F15, C5-PL-14, C5-E2-07/C5-PL-03, C5-PL-02, C5-PL-01, C6-C-10/C6-LUX, C1-A-18, C5-GS-03, C3-F20, C2-26.
- **10.4:** plano-D59 (Google Vault, 5 anos, todos os usuários; C2-07) detalhado dentro do bloco de auditoria.
- **Glossário:** linhas revistas "Carteira / rodízio", "ICP", "SDR / Closer" e "Lead / LDR", com o vocabulário da DD-41.
  - Linhas novas: IPC; Ativo / Ex-cliente / Prospect (com S01: `INATIVO` = ex-cliente, `NAO_ATIVADO` = prospect); Empresa protegida; Inteligência Comercial; BDR; Gatekeeper; Confederação / Central / Singular / PAC; Grupo econômico; Situação na Receita (C4-C05, C5-CL-09).
  - Também novas: Videochamada de validação; Faturamento mensal; os termos de operação da C2-17, com "a confirmar" onde a fonte não dá o significado; Banco de horas, DQP e Controlar; Pink e Cérebro, AtomicaBR e Zap Webb (C5-ME-22).
  - OCF já existia; conferida e mantida.

### Capa (00)
- A versão passa a 1.2. Entram as 6 linhas de "o que mudou" e os 2 anexos novos na lista: `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` e `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md`.
- Três avisos de "CONFLITO NAS DECISÕES DO DONO" já resolvidos (e-mail, DD-35; transportadoras, DD-36) foram trocados pelo texto resolvido, citando DD-45 e DD-46.

### Parte 08
- **8.2:**
  - Linha de e-mail: Fuxico (DD-03/DD-35) no lugar de "Zapp e-mail".
  - Prêmios (C6-C-04): Champions apura, DP paga, DD-55.
  - Contas a Pagar: Finance paga e avisa "pago".
  - Linha nova dos **robôs 1746 e 3096** (comprovante enviado 2 vezes) → **Supply envia uma vez, pelo Zapp** (correção do dono).
  - Linhas novas: SPA 1752 → Finance (C5-PL-13; REGRAS B7); **Conserto 1744 → Estoki** (C5-E2-07, C5-PL-03); catálogo do CRM → Gifts (C5-GS-09); ferramentas antigas (C2-28; a voz foi para o Hello pela DD-18, e não para o Zapp/WaVoip como dizia o achado).
- **8.3:** nota de histórico (C2-26, C6-C-12).
- **8.4:**
  - Fuxico → registro no Singu e Champions (o plano-D8 foi superado).
  - Linha nova da ponte do ponto, `gestao_time_promo` (C5-CL-04, NÃO VERIFICADO se ainda roda).
  - Ordem segura de desligamento com os passos 5–6 (C5-E3-14) e "apagar = desativar/arquivar" (C5-E3-10).
- **Fim do capítulo:** regra do dono para integração bancária, em que só o Abner (TI) tem acesso à produção e às senhas (C4-F03).

### Parte 08-B
- **Linha P23:** o Finance paga e avisa "pago"; o comprovante sai pelo Supply, uma vez, pelo Zapp.
- **Fluxo `[1] Financeiro - recebe ordem`:** o texto foi corrigido para ficar coerente.
- **`Proposta Comercial PDF`:** vai para o Gifts, com a figura de reserva (C5-M-06); os textos fixos viraram divergência histórica.
- **Linhas novas:**
  - avisos de gestão (C5-LG-16, ligados à DD-42, NÃO VERIFICADO se ainda ativos);
  - premiações (C6-C-04).
- **Regra para a migração, itens 6 a 9:**
  - 6: variáveis do n8n (C5-E3-11, DD-57);
  - 7: a carga não copia a desativação automática de SKU (C5-CT-08);
  - 8: limites diários das APIs SPOT/XBZ (C3-C07);
  - 9: avisos de frete (C5-LG-07).
- **Alertas de segurança, itens 4 a 7:** C5-E3-12, mais a referência à regra bancária (C4-F03).

### Anexo de cobertura
- **§1:** linha nova com o resumo das coberturas da v1.2.
- **§4.3, §5.2, §5.6 e §8:** as lacunas aparecem como lidas na v1.2.
- **§5.3:**
  - Aquarella corrigida: é conta auxiliar da Promo, não outra empresa (C6 parte A);
  - Ti02: 13 projetos, todos vazios.
- **§9 novo:**
  - 9.1: números por fatia, de C1 a C6 (a)–(e);
  - 9.2: o que ainda ficou de fora (.wav, mídia/zips, ~20 projetos Ti01, planos 01/03/04 e itens cortados de E01–E17, base de conhecimento do Lovable C5-IF-05), com a cautela C5-ME-10 sobre a cidade da sede;
  - 9.3: segredos, só por caminho (C2-31, C3 partes C/D e C3-E-12, C4 §1.3, C5 inclusive C5-LG-18, C6 partes A/B/C/D), como pendência de troca para o dono.

## 2. Não aplicado e por quê

- **C2-07 (plano-D59) não entrou na 10.1 como "decidida".** O README dos planos (`claude-planos-00-README.md:256`) diz "D42–D60 propostas, com recomendação". Por isso ficou na 10.4, como proposta.
- **Totais do servidor no §4.2 (2.018 / 518 / 26%) não foram recalculados.** Cada COB contou com critério próprio: C1 e C2 incluem material de terceiros e duplicatas, e há sobreposição com o que já tinha sido citado. O §9.1 diz que os totais não se somam.
- **Achados com "Onde entra" em capítulos de outros editores** ficam só registrados aqui, sem edição:
  - P02/P03 (rodízio e carteira);
  - P07 (frete, markup);
  - P16 (3 consultas de crédito, C5-PL-13);
  - P23/P41 (texto de pagamento);
  - P29/P33;
  - P36 (Bling);
  - P38 (avisos de frete, C5-LG-07);
  - P40 (C6-C-09);
  - Parte 4/5 (rotinas, organograma, régua de prazos de C1-B-01);
  - fichas da Parte 6 (Singu, Gifts R4, Zapp, Fuxico, Multiplixe, DP).

  A Parte 10 numera as decisões para que eles citem.
- **C3-F11 (valores para BlaBlaCar e ônibus), C3-E-05 (Só Marcas) e demais "decisões do dono" dos COB que já estão em P/fichas de outros editores:** C3-E-05 entrou na DD-56. C3-F11 não foi numerada: os protocolos de transporte são da Parte 3/5 (outro editor). Se o coordenador quiser, ela vira a DD-88.
- **Cópias de trabalho com segredos em pastas de validação** não foram citadas no anexo do manual, porque são pastas de rascunho e não fontes. Ficam aqui como pendência do coordenador:
  - `validacao/srv/C4/quarentena-segredos/`;
  - `validacao/srv/H7/BANCO DE DADOS - SUPABASE - EMPRESAS__CREDENCIAIS_ESTADO_CRM.md.txt`;
  - `validacao/srv/H2`, `H5` e `H7`;
  - `validacao/c5-partes/h3work` e `h10work`.

  A regra do dono proíbe apagar. Mover para fora da pasta que será publicada.

## 3. Para o coordenador

1. **Copiar `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` para `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md`**, porque a capa, a DD-43 e a 8.2 já apontam para lá. Fazer o mesmo com `capitulos/anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` → `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`.
2. **Corrigir a seção B2 de `REGRAS-PAGAMENTO-FORNECEDOR.md`.** Hoje ela diz que o Finance envia o comprovante. Pela correção do dono, quem envia é o **Supply, uma vez, pelo Zapp**, e o Finance paga e avisa "pago". O E10 não editou esse arquivo, porque não é dele.
3. **Ligações entre capítulos:**
   - a linha 8.2 do Conserto agora aponta o Estoki (P29), e a 10.3.2 registra a troca; quem cuida de P29/P31–P33 deve conferir;
   - a DD-41 cita "10.3.2", e a DD-23 cita "anexo Cobertura das Fontes, §9.3".
4. **Conflitos que ficam abertos e dependem do dono:**
   - a DD-74 (Z-D7, e-mail no Zapp × Fuxico) choca com DD-03/DD-35/DD-45; a recomendação segue a DD-03;
   - a DD-75 (SMS) tem custo de provedor e precisa do OK.
