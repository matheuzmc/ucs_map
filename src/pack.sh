set -eu
cd "$(dirname "$0")"
cp LEIA-ME.txt CC-BY-NC-SA-4.0.txt ../../UCS-detalhada/
../node_modules/.bin/esbuild app.js --bundle --minify --outfile=bundle.js
../.venv/bin/python - <<'PY'
from pathlib import Path as P
import base64
p=P('page.html').read_text().replace('/*LICENSE*/','/*'+P('../node_modules/three/LICENSE').read_text()+'*/')
b=P('bundle.js').read_text().replace('DATA_GLB',base64.b64encode(P('../../UCS-detalhada/UCS.glb').read_bytes()).decode()).replace('</script','<\\/script')
P('../../UCS-detalhada/UCS-3D.html').write_text(p.replace('APP_BUNDLE',b))
PY
