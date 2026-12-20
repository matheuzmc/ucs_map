# UCS detalhada

Use o índice local do Codebase Memory para encontrar símbolos e consultar trechos pequenos antes de abrir arquivos inteiros. Em sessões sem MCP, use a CLI a partir da pasta deste projeto.

- Liste os projetos com `node cbm.mjs list_projects`.
- Consulte uma função com `node cbm.mjs search_graph --project workspace-ucs_map --name-pattern '^altitude$'`. Ajuste o nome do projeto se a pasta mudar.
- Atualize o índice com `npm run index` após alterações de código.
- As fontes do visualizador são `src/app.js` e `src/page.html`. A geometria é definida em `src/campus.py`, `src/build.py` e `src/detalhes.py`. Consulte o README para reconstruir e verificar a maquete.
- Evite carregar o HTML gerado, a malha e os arquivos de dependências como contexto. O HTML contém o modelo binário completo.
