# _fonte — fonte editável do Manual e scripts de montagem

- `capitulos/`: o texto-fonte de cada Parte e anexo (é o que se edita). O `ECOSSISTEMA/` na raiz do repo é **gerado** a partir daqui.
- `scripts/montar-v1.3.sh`: monta o manual único, copia capítulos e anexos, gera os registros de mudança, publica `fontes/` e roda a pós-montagem.
- `scripts/publicar-fontes.sh`: publica os relatórios-fonte e **barra** qualquer arquivo com padrão de segredo.
- `scripts/pos-montagem.py`: ajusta referências a arquivos de trabalho não publicados, reduz endereços de webhook do n8n ao nome e faz a varredura ampla de segredos em todo o publicado (sai com erro se achar).
- `scripts/gera_indice.py` (índice JSON) e `scripts/gera_311.py` (seção 3.11 da jornada).
- Os scripts ainda usam os caminhos de trabalho `~/projetos/_tmp/claude/manual/` (capitulos/ e validacao/) e publicam em `~/projetos/_docs/ECOSSISTEMA/`; para editar: copie `_fonte/capitulos/` para lá, rode o `montar`, e envie a pasta gerada + a fonte por PR.
