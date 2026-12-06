# Roteiro — leitura das "Regras de automação" de todos os funis do Bitrix24 (pelo Chrome do dono)

Aprovado pelo dono em 06/12/2026 ("pode vasculhar como usuário"). Para rodar no **Claude Code do Windows** (app Claude Desktop → aba Code, ou terminal do Windows) com a extensão **Claude in Chrome** conectada (`/chrome`) e o Chrome logado no Bitrix. No Windows este arquivo fica em:
`\\wsl.localhost\Ubuntu-24.04\home\joaquim_ataides\projetos\_tmp\claude\manual\validacao\ROTEIRO-BITRIX-ROBOS.md`

## Regras
- **Só leitura.** Abrir a tela e LER. Nunca clicar em Salvar, Excluir, Adicionar robô/gatilho, arrastar, nem abrir menus de ação que mudem algo. Se um modal pedir confirmação, cancelar (Esc).
- Abrir cada robô só para ler o detalhe (clicar no nome do robô abre a configuração); fechar com Cancelar/Esc.
- Não copiar segredos (token em URL de webhook: escrever `***`). Pessoas: nome + cargo só quando forem responsáveis fixos.
- Uma aba nova, fechada no fim.

## Lista de telas (458 funis)
`ROTEIRO-BITRIX-ROBOS-lista.md` (mesma pasta): uma linha por funil com o endereço da tela de automação. Comece pela **Solicitação | Revenda (2212)** — ex.: `https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1580/` — e siga a lista. Funis com 0 robôs: registrar "sem robô" em 1 linha.


## CRM (além das SPAs) — ler também
- **Lead** (`/crm/lead/automation/0/`), **Negócio** — todos os funis (`/crm/deal/automation/<id>/`, inclusive "Negócio Distribuído"), **Orçamento** (`/crm/quote/automation/0/`) e **Fatura** — gatilhos e robôs por etapa, como nas SPAs.
- **Empresa e Contato** não têm etapas: ler a lista de **Processos de negócio** de cada um (CRM → Configurações → Automação → Processos de negócio) e o que roda "ao criar/ao alterar"; os 19 modelos já decodificados pela API estão em `bx2/B2/dec/` — só anotar o que a tela mostrar a mais.
- **Configurações gerais de automação do CRM** que a API não entrega (ex.: regras de distribuição de leads, criação automática de lead por ligação/e-mail/canal aberto, regras de duplicidade, "automação de atividades"): anotar cada uma.
- SPAs com versão antiga e 2.0 (ex.: Compras e Compras 2.0): ler AS DUAS.

## O que anotar por funil
Para cada **etapa** (coluna), na ordem:
1. **Gatilhos** (faixa de cima, "Gatilhos"): nome do gatilho, condição, para qual etapa move.
2. **Robôs** da etapa, na ordem: nome/tipo do robô; **quando** roda (ao entrar na etapa / após X tempo / em horário); **condição** (se houver); **o que faz** (muda campo X para Y; cria item na SPA Z/funil W; cria tarefa para quem, prazo; envia notificação/e-mail/WhatsApp para quem e texto resumido; chama webhook — host e caminho sem token; inicia BizProc nº; espera; move etapa); **responsável** (se fixo).
3. Robôs desligados/pausados: marcar.

## Saída
Salvar em `\\wsl.localhost\Ubuntu-24.04\home\joaquim_ataides\projetos\_tmp\claude\manual\validacao\bx2\ROBOS\` um arquivo por entidade: `ROBOS-<entityTypeId>.md` (ex.: `ROBOS-2212.md`), com uma seção por funil, uma tabela por etapa. No fim, `ROBOS-RESUMO.md` com: total de funis lidos, funis com robô, total de robôs e gatilhos, e os que não abriram (com o motivo).
Depois, no WSL, o Claude junta isso ao anexo `capitulos/anexo-BITRIX24-AUTOMACOES-E-KANBANS.md` com o herdeiro de cada robô no sistema novo (sem consertar o Bitrix — só aprender e replicar melhorado).
