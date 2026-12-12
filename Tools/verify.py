import csv, json, pathlib, subprocess, re
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
P=json.load(open('Plates/layout.json'));d=json.load(open('Assembly.json'))['parts']
rows=[]
for name,ls in P.items():
 f=Path('Plates')/(name+'.3mf');p=Path('tmp/slice')/name
 info=subprocess.check_output(['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio','--info',str(f)],text=True)
 r=json.load(open(p/'result.json'));a=r['sliced_plates'][0]
 header=open(p/'plate_1.gcode').read(1200)
 labels=set(re.findall("^; OBJECT_ID: ([0-9]+)",open(p/"plate_1.gcode").read(),re.M)) if len(ls)>63 else [1] if len(ls)==1 else re.search('model label id: (.*)',header)[1].split(',')
 n=info.count('manifold = yes')
 assert len(ls)==len(labels)==n and r['return_code']==0 and not a['warning_message'],(name,n,len(ls),len(labels))
 assert abs(sum(float(m) for m in re.findall('^volume = ([.0-9]+)',info,re.M))-sum(d[k]['volume'] for k,*_ in ls))<4
 rows.append([name,n,round(a['filaments'][0]['total_used_g'],2),round(a['total_predication']/3600,3),round(r['layer_height'],2),'4 mm' if 'Shafts' in name else 'none',r['error_string']])
with open('Validation/Bambu.csv','w') as f:
 w=csv.writer(f);w.writerow(['plate','manifold_objects','PLA_g','hours','layer_mm','brim','status']);w.writerows(rows)
for i in [1,2,3]:print(i,sum(x[i] for x in rows[1:-2]))
