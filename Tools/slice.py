from pathlib import Path
import os,json,subprocess,sys,concurrent.futures
os.chdir(Path(__file__).resolve().parents[1])
bb=Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL')
def preset(folder,name):
 path=bb/folder/(name+'.json');d=json.load(open(path))
 if 'inherits' in d:
  p=preset(folder,d.pop('inherits'));p.update(d);return p
 return d
for k,folder,name in [('X','machine','Bambu Lab X1 Carbon 0.4 nozzle'),('P','process','0.16mm Optimal @BBL X1C'),('F','filament','Generic PLA')]:
 d=preset(folder,name)
 if k=='P':d.update(wall_loops='4',sparse_infill_density='22%',wall_generator='arachne',brim_type='no_brim',elefant_foot_compensation='0.15')
 json.dump(d,open('tmp/'+k+'.json','w'),indent=2)
d=json.load(open('tmp/P.json'))
d.update(brim_type='outer_only',brim_width='4',brim_object_gap='0.12')
json.dump(d,open('tmp/Brim.json','w'))
def run(f):
 out=Path('tmp/slice')/f.stem;out.mkdir(parents=True,exist_ok=True)
 with open(out/'log.txt','w') as log:
  cmd=[str(bb.parent.parent.parent/'MacOS/BambuStudio'),'--debug','2','--load-settings','tmp/X.json;tmp/Brim.json' if 'Shafts' in f.name else 'tmp/X.json;tmp/P.json','--load-filaments','tmp/F.json','--orient','0','--arrange','0','--slice','0','--outputdir',str(out.absolute()),str(f.absolute())]
  proc=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,timeout=150)
 print(f.name,proc.returncode,flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,sorted(Path('Plates').glob(sys.argv[1]+'*.3mf'))))
