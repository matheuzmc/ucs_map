# UCS detalhada

## Início de um chat

- Confira `git status -sb`, a revisão atual, `README.md` e `docs/ambiente.md`. Para mudanças no campus, consulte `docs/conferencia-setores.md` e `src/LEIA-ME.txt`.
- Se a instalação ou a maquete estiver ausente, rode `bash scripts/setup.sh` na raiz. Valide com `npm run check`. O script gera os artefatos em `../UCS-detalhada` e preserva o Blender existente.
- Mantenha apenas a UCS detalhada. Preserve os acessos cinza, sem caminhos brancos sobrepostos, atalhos de setor ou botão do Maps, salvo nova orientação.
- **Ao adicionar, trocar ou remover ferramentas**, atualize `scripts/setup.sh`, os manifestos e `docs/ambiente.md` no mesmo commit. Teste em clone limpo e repita a instalação. Registre as decisões e pendências que outro chat precisará conhecer.

## Codebase Memory

Use o índice local do Codebase Memory para encontrar símbolos e consultar trechos pequenos antes de abrir arquivos inteiros. Em sessões sem MCP, use a CLI a partir da pasta deste projeto.

- Liste os projetos com `node cbm.mjs list_projects`.
- Consulte uma função com `node cbm.mjs search_graph --project workspace-ucs_map --name-pattern '^altitude$'`. Ajuste o nome do projeto se a pasta mudar.
- Atualize o índice com `npm run index` após alterações de código.
- As fontes do visualizador são `src/app.js` e `src/page.html`. A geometria é definida em `src/campus.py`, `src/build.py` e `src/detalhes.py`. Consulte o README para reconstruir e verificar a maquete.
- Evite carregar o HTML gerado, a malha e os arquivos de dependências como contexto. O HTML contém o modelo binário completo.
