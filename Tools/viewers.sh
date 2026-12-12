#!/bin/bash
set -e
cp Tools/export.py Variant228/Tools/
.venv/bin/python Tools/export.py >tmp/export.log
.venv/bin/python Variant228/Tools/export.py >Variant228/tmp/export.log
Tools/node_modules/.bin/esbuild Tools/view.js --bundle --minify --outfile=tmp/main.js
.venv/bin/python - <<'PY'
from pathlib import Path
for folder in [Path('.'),Path('Variant228')]:
 second=folder.name=='Variant228'
 s=Path('Tools/view.html').read_text()
 if second:s=s.replace('href="Evidence/', 'href="../Evidence/').replace('href="output/', 'href="../output/').replace('href="Variant228/Antikythera.html"','href="../Antikythera.html"').replace('229T · Switch to 228T','228T · Switch to 229T')
 for k in ['data','main']:s=s.replace('/*'+k.upper()+'*/',((folder if k=='data' else Path('.'))/('tmp/'+k+'.js')).read_text().replace('</script>',r'<\/script>'))
 (folder/'Antikythera.html').write_text(s)
PY
