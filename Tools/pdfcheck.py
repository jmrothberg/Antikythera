from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,sys
for name in sys.argv[1:]:
 p=Path('tmp/previews')/name;p.mkdir(exist_ok=True,parents=True)
 subprocess.run(['pdftoppm','-scale-to','790','-png','output/pdf/'+name+'.pdf',str(p/'pg')],check=True)
 files=sorted(p.glob('pg*.png'));w=180 if len(files)>20 else 245;h=int(w*1.44);n=7 if len(files)>20 else 4
 out=Image.new('RGB',(n*w,h*((len(files)+n-1)//n)),(193,204,201))
 for i,f in enumerate(files):
  im=Image.open(f);im.thumbnail((w-5,h-6));out.paste(im,(w*(i%n),h*(i//n)))
 out.save('tmp/'+name+'.jpg',quality=88);print(name,len(files))
