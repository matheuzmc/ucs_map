# Retomar a maquete da UCS

## Configuração única no Codex Cloud

Abra **Configurações → Codex Cloud → Ambientes → maquete UCS 3D**. Confira se `matheuzmc/ucs_map` está na branch `main` e montado em `ucs_map`. No campo **Script de instalação**, salve somente esta linha.

```bash
bash /workspace/ucs_map/scripts/setup.sh
```

Use **Atualizar ambiente** ou **Salvar para chats futuros**, de acordo com a tela. Se o editor oferecer um chat de configuração, aplique as alterações nele, rode o comando, confira o resultado e salve para chats futuros. Aguarde a conclusão. **Aplicar a este chat** por si só afeta a instância aberta. Para confirmar a configuração, abra outro chat selecionando o ambiente salvo e confira as etapas abaixo.

Mantenha o comando curto. Assim a implementação fica versionada com o projeto. Se a montagem mudar, ajuste o caminho. Não é preciso preencher uma habilidade de inicialização, abrir uma porta, ativar SSH nem adicionar segredos para gerar a maquete. A instalação inicial requer acesso ao registro npm, PyPI e aos arquivos de release do Codebase Memory no GitHub.

## Verificação em um chat sem histórico

1. Na raiz do projeto, consulte `git status -sb` e `git log -1 --oneline`. Confira se o checkout contém a revisão esperada. Um ambiente já em execução ou restaurado pode conter arquivos antigos. Preserve edições locais.
2. Leia `AGENTS.md`, o [README](../README.md) e a [conferência por setor](conferencia-setores.md). A geometria, as fontes e as limitações estão documentadas em [LEIA-ME](../src/LEIA-ME.txt).
3. Execute `node cbm.mjs list_projects` e `npm run check`. Confira a raiz do índice e a existência de `../UCS-detalhada/UCS-3D.html`. Se faltar alguma dependência ou a maquete, execute `bash scripts/setup.sh`. Se só o índice estiver desatualizado, use `npm run index`.
4. Para alterações visuais, rode `npm test`. Ele usa o Chromium sem interface e grava imagens na pasta de saída. A publicação pelo Sites é uma ação separada.

## O que o instalador prepara

- O script foi feito para a imagem Linux com Git, Bash, Node 24, npm 11, Python 3.12 com venv, Chromium e Blender 4.3. Verifica os programas do sistema e indica o que falta se a imagem mudar.
- Instala as dependências de `package-lock.json` com `npm ci`, incluindo esbuild, Three.js e Codebase Memory. Usa o proxy do ambiente e caches locais. Reaproveita os pacotes quando a instalação está íntegra e os manifestos e o Node continuam iguais.
- Cria `.venv` e instala `requirements.txt`. Os comandos npm chamam esse Python diretamente. Evite depender de ativações de terminal, de arquivos de outro chat ou de pacotes globais.
- Regenera GLB, DXF, GeoJSON, CSV, HTML e metadados. Valida a maquete, cria o Blender se faltar e atualiza o índice em `.cache`. Um `UCS.blend` existente é preservado. Para substituí-lo a partir da geometria atual, guarde antes qualquer edição manual e use `npm run blender`.
- A instalação não publica o site, não transfere credenciais e não executa o teste visual completo. A pasta `../UCS-detalhada` fica fora do Git. Guarde separadamente qualquer arquivo manual que os geradores não possam reproduzir.

## Manutenção obrigatória

Sempre que adicionar, substituir ou remover uma ferramenta, atualize **no mesmo commit** o [instalador](../scripts/setup.sh), os manifestos afetados e este guia. Inclua o comando de verificação da ferramenta, as versões necessárias e qualquer nova exigência de rede. Para npm, atualize também o lockfile. Para novos caches, revise `.gitignore` e `.cbmignore`. Teste em um clone limpo, repita a instalação e confira `npm test` e `git status --short`. Se houver uma imagem salva com ferramentas pré-instaladas, atualize-a quando necessário.

## Continuidade do trabalho

O Git guarda o código, as instruções e as decisões registradas. O índice é local e recriável. O histórico do chat, as tarefas em aberto e arquivos externos não são reconstruídos pelo índice. Antes de trocar de chat, registre decisões, testes, pendências e próximo passo no repositório ou em uma issue e garanta que a versão desejada esteja na branch usada pelo ambiente. Skills de gestão são opcionais e precisam estar disponíveis para o novo chat se o fluxo depender delas.
