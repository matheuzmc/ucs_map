# UCS detalhada

Este repositório contém o código da maquete. Os arquivos de uso ficam em `../UCS-detalhada`. O HTML funciona sozinho e exige um navegador com WebGL 2. A cópia publicada no Sites usa esse mesmo HTML como `dist/index.html`.

## Instalação e retomada

Execute `bash scripts/setup.sh` na raiz do repositório. No Codex Cloud, salve `bash /workspace/ucs_map/scripts/setup.sh` no campo **Script de instalação** do ambiente **maquete UCS 3D**. Consulte o [guia de configuração e retomada](docs/ambiente.md) para validar um chat novo e manter o script atualizado.

A versão atual preserva as vias e os acessos cinza e omite os caminhos brancos sobrepostos. A [maquete publicada](https://ucs-maquete-3d-caxias.shortmonk32.chatgpt.site/) é atualizada separadamente pelo Sites.

## Codebase Memory

O projeto usa codebase-memory-mcp 0.13.0 como dependência de desenvolvimento. O script de instalação prepara o índice local. O arquivo `.codex/config.toml` inicia o servidor MCP pelo Node ao abrir o repositório como projeto confiável no Codex. A CLI funciona independentemente dessa integração.

```sh
npm run index
node cbm.mjs list_projects
node cbm.mjs search_graph --project workspace-ucs_map --name-pattern '^switchMode$'
```

Use o nome devolvido por `list_projects` se o caminho mudar. O índice em `.cache` é local e recriável. Não faz parte do site nem do ZIP. A redução do contexto depende das consultas feitas.

## Construção

1. Prepare o ambiente com `bash scripts/setup.sh`. Os comandos abaixo usam automaticamente a pasta `.venv`.
2. Use `npm run model` para recriar a malha, o DXF, os dados geográficos e os metadados do visualizador. A janela de relevo da UCS já está em `src/fabdem-ucs.npy`. Para editar apenas a interface, use os dados já gerados.
3. Execute `npm run build` e `npm run check`. Para recriar o arquivo editável use `npm run blender` no Blender 4.3.
4. Use `npm test` na raiz do repositório para testar a interface offline e atualizar as imagens. O teste usa Chromium disponível no PATH.

O uso dos dados de relevo e do modelo segue a licença CC BY-NC-SA 4.0. Consulte `src/LEIA-ME.txt` para fontes, precisão e créditos.

A [revisão com o Google Maps](docs/revisao-maps.md) descreve as referências por setor e as hipóteses usadas para os três volumes adicionais.

A [conferência posterior por setor](docs/conferencia-setores.md) documenta a extensão leste, os 78 volumes, as 455 amostras de altitude e as referências de cada revisão.
