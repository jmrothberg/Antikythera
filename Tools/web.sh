#!/bin/sh
set -e
Tools/node_modules/.bin/esbuild Tools/view.js --bundle --minify --outfile=tmp/main.js
.venv/bin/python - <<'PY'
from pathlib import Path
s=Path('Tools/view.html').read_text()
for k in ['data','main']:s=s.replace('/*'+k.upper()+'*/',Path('tmp/'+k+'.js').read_text().replace('</script>',r'<\/script>'))
Path('Antikythera.html').write_text(s)
PY
