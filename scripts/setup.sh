#!/usr/bin/env bash
# Instalação do ambiente Codex da UCS. Ao adicionar, trocar ou remover uma
# ferramenta, atualize este script, as dependências e o guia no mesmo commit.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
trap 'printf "Falha na instalação da UCS, linha %s. Consulte docs/ambiente.md.\n" "$LINENO" >&2' ERR

# Ferramentas fornecidas pela imagem Linux do Codex Cloud.
for tool in git node npm python3 chromium blender sha256sum; do
  command -v "$tool" >/dev/null || { echo "Ferramenta ausente na imagem do ambiente: $tool" >&2; exit 1; }
done
node --version
python3 --version
chromium --version
blender --version | sed -n '1p'

# O diretório pessoal pode ser somente leitura. O instalador nativo do
# Codebase Memory usa o cliente HTTP do Node e precisa do proxy da nuvem.
export XDG_CACHE_HOME="$PWD/.cache"
export npm_config_cache="$PWD/.cache/npm" PIP_CACHE_DIR="$PWD/.cache/pip"
export npm_config_update_notifier=false PIP_DISABLE_PIP_VERSION_CHECK=1
export NODE_USE_ENV_PROXY=1
unset PYTHONPATH PYTHONHOME
mkdir -p .cache

# Instale também as dependências de desenvolvimento, inclusive o indexador.
# Em uma retomada, evite baixar novamente o binário se a instalação for válida.
stamp=node_modules/.ucs-install
key=$(sha256sum package.json package-lock.json; node -p 'process.platform + process.arch + process.version')
if [[ ! -f "$stamp" || "$(cat "$stamp")" != "$key" || ! -x node_modules/.bin/esbuild ]] ||
   ! npm ls --depth=0 >/dev/null 2>&1 || ! node cbm.mjs list_projects >/dev/null 2>&1; then
  npm ci --include=dev --no-audit --no-fund
  node cbm.mjs list_projects
  printf '%s\n' "$key" > "$stamp"
fi

if [[ ! -x .venv/bin/python ]]; then
  python3 -m venv .venv
fi
.venv/bin/python -m pip install --quiet -r requirements.txt
.venv/bin/python -m pip check

# A maquete é gerada a partir do repositório, sem publicar ou fazer push.
# Preserve o arquivo editável do Blender, que pode conter alterações manuais.
npm run model
npm run build
npm run check
if [[ ! -e ../UCS-detalhada/UCS.blend ]]; then
  npm run blender
fi
npm run index
node cbm.mjs list_projects
echo 'UCS pronta. Leia AGENTS.md e docs/ambiente.md. Para testar a interface, execute npm test.'
