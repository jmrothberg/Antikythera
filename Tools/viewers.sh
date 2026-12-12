#!/bin/bash
set -eu
mkdir -p tmp Variant228/tmp Variant228/Tools
cp Tools/export.py Variant228/Tools/
.venv/bin/python Tools/export.py >tmp/export.log
.venv/bin/python Variant228/Tools/export.py >Variant228/tmp/export.log
Tools/node_modules/.bin/esbuild Tools/view.js --bundle --minify --outfile=tmp/main.js
.venv/bin/python - <<'PY'
from pathlib import Path
from hashlib import sha256
import re
base='https://jmrothberg.github.io/Antikythera/'
def asset(path,contents):
 path.write_text(contents)
 return path.name+'?v='+sha256(contents.encode()).hexdigest()[:12]
js=Path('tmp/main.js').read_text()
script=asset(Path('viewer.js'),js)
for folder in [Path('.'),Path('Variant228')]:
 second=folder.name=='Variant228'
 s=Path('Tools/view.html').read_text()
 if second:
  s=s.replace('href="Evidence/', 'href="../Evidence/').replace('href="output/', 'href="../output/').replace('href="Variant228/Antikythera.html"','href="../Antikythera.html"').replace('229T · Switch to 228T','228T · Switch to 229T').replace(base+'Antikythera.html',base+'Variant228/Antikythera.html')
 data=(folder/'tmp/data.js').read_text()
 model=asset(folder/'mechanism.js',data)
 tags='<script>/*DATA*/</script><script>/*MAIN*/</script>'
 assert tags in s
 # The page itself must be small enough for Messages. Serve the geometry and
 # renderer separately, retaining an independent, completely self-contained file.
 web=s.replace(tags,'<script src="'+model+'"></script><script src="'+('../' if second else '')+script+'"></script>')
 assert len(web.encode())<1000000
 (folder/'Antikythera.html').write_text(web)
 if not second:Path('index.html').write_text(web)
 offline=s.replace('/*DATA*/',data.replace('</script>',r'<\/script>')).replace('/*MAIN*/',js.replace('</script>',r'<\/script>'))
 offline=re.sub(r'<link rel="(?:apple-touch-icon|icon)"[^>]+>\n','',offline)
 (folder/'Antikythera-offline.html').write_text(offline)
PY
