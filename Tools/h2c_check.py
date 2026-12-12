"""Read the exported projects and check object geometry, paths and tooth coverage."""
from pathlib import Path
import subprocess,zipfile,re,json,os,math,xml.etree.ElementTree as ET
import numpy as np
os.chdir(Path(__file__).resolve().parents[1])
import sys
full='--full' in sys.argv
src=Path('tmp/full' if full else 'tmp/h2c');sizes=json.load(open(src/'sizes.json'));d=json.load(open('Assembly.json'))['parts'];P=json.load(open('Tools/H2C-full.json' if full else 'Tools/H2C-layout.json'))
exe='/Applications/BambuStudio.app/Contents/MacOS/BambuStudio'
report=[];allkeys=[];teeth=0
for i,(path,plan) in enumerate(zip(sorted(Path('H2C','100%' if full else '75%').glob('*.3mf')),P)):
 q=src/path.stem
 r=json.load(open(q/'result.json'));a=r['sliced_plates'][0]
 assert r['return_code']==0 and len(r['sliced_plates'])==1 and not a['warning_message'] and len(a['filaments'])==1
 assert '[error]' not in (q/'export.log').read_text()
 # 02.09.02.62 reports these three diagnostics on both stock H2C controls.
 # Verify their provenance and location, and surface them in the report.
 diagnostics=[v for v in (q/'slice.log').read_text().splitlines() if '[error]' in v]
 controls=['T1001','T65535','T65279']
 if diagnostics:
  assert len(diagnostics)==3 and all('GCodeProcessor.cpp' in v and f'Invalid T command ({token}).' in v for v,token in zip(diagnostics,controls)),diagnostics
  print(path.stem,'H2C stock template diagnostics:',*controls)
  found=[];state='start'
  with open(q/'plate_1.gcode') as f:
   for line in f:
    if line.startswith('; MACHINE_START_GCODE_END'):state='model'
    if line.startswith('; MACHINE_END_GCODE_START'):state='end'
    if line.startswith('T') and line.strip() in controls:found.append((state,line.strip()))
  assert found==[('start','T1001'),('end','T65535'),('end','T65279')],found
 info=subprocess.check_output([exe,'--info',str(path.resolve())],stderr=subprocess.STDOUT,text=True)
 assert info.count('manifold = yes')==len(plan) and '[error]' not in info
 vols=np.array([float(t)for t in re.findall(r'^volume = ([\d.]+)',info,re.M)])
 ref=np.array([sizes[k]['volume'] for k,*_ in plan])
 assert np.allclose(vols,ref,rtol=0.0001,atol=.05),np.max(abs(vols-ref))
 with zipfile.ZipFile(path) as z:
  assert z.testzip()==None and len(z.namelist())==len(set(z.namelist())) and not any(n.endswith('gcode') for n in z.namelist())
  cfg=json.loads(z.read('Metadata/project_settings.config'))
  assert cfg['printer_settings_id']=='Bambu Lab H2C 0.4 nozzle' and cfg['wall_generator']=='arachne' and cfg['filament_settings_id']==['Generic PLA @BBL H2C 0.4 nozzle']
  sysmachine=Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL/machine')
  for template in json.load(open(sysmachine/'Bambu Lab H2C 0.4 nozzle.json'))['include']:
   ref=json.load(open(sysmachine/(template+'.json')))
   for field in ref:
    if field.endswith('_gcode'):assert cfg[field].strip()==ref[field].strip(),field
  assert abs(float(cfg['layer_height'])-(.10 if i==2 else .16 if full else .15))<1e-5 and 'wall_loops' in cfg['different_settings_to_system'][0]
  assert cfg['curr_bed_type']=='Textured PEI Plate' and cfg['wall_loops']=='4' and cfg['enable_support']=='0'
  assert cfg['brim_type']==('outer_only' if i==1 else 'no_brim')
  obj=ET.fromstring(z.read('Metadata/model_settings.config'))
  partnames=[o.find("metadata[@key='name']").get('value') for o in obj.findall('object')]
  assert len(obj.findall('plate'))==1 and partnames==[k for k,*_ in plan]
  assert len(obj.findall('plate/model_instance'))==len(plan)
  transforms=[list(map(float,v.get('transform').split())) for v in ET.fromstring(z.read('3D/3dmodel.model')).findall('.//{*}item')]
  for (k,x,y,theta),t in zip(plan,transforms,strict=True):
   assert np.allclose(t[-3:],[x,y,sizes[k]['h']/2],atol=.001),(k,t)
  allkeys+=partnames
 with open(q/'plate_1.gcode')as f:header=f.read(2000)
 tags=list(map(int,re.search('model label id: (.*)',header)[1].split(',')))
 heights=list(map(float,re.search('object max height: (.*)',header)[1].split(',')))
 if i<2:
  with open(q/'plate_1.gcode') as g: assert sum(line.startswith('; FEATURE: Brim') for line in g)>=5
 assert len(tags)==len(plan)==len(heights) and all(abs(h-sizes[k]['h'])<=.08001 for h,(k,*_) in zip(heights,plan))
 pts={tag:[] for tag in tags}
 layer=0;objid=None
 with open(q/'plate_1.gcode') as f:
  for line in f:
   if line.startswith('; CHANGE_LAYER'):
    layer+=1;objid=None
    if layer>8:break
   if line.startswith('; OBJECT_ID:'):objid=int(line.split(':')[1])
   if objid in pts and line.startswith(('G1 X','G2 X','G3 X')) and ' E' in line and ' E-' not in line:
    xy=re.match(r'G[123] X([.\d-]+) Y([.\d-]+)',line)
    if xy:pts[objid].append((layer,float(xy[1]),float(xy[2])))
 per=0
 for label,(k,x,y,t) in zip(tags,plan):
  assert pts[label],k
  b=d[k]
  if 'teeth' not in b:continue
  n=b['teeth'];teeth+=n;per+=n;assert t==0
  for level in [1,8]:
   xy=np.array([p[1:] for p in pts[label] if p[0]==level])-[x,y]+sizes[k]['center']
   ang=np.mod((np.arctan2(xy[:,1],xy[:,0])-b['clock'])*n/(2*np.pi),n)
   radii=np.linalg.norm(xy,axis=1)
   far=np.zeros(n);np.maximum.at(far,np.rint(ang).astype(int)%n,radii)
   pitch=n*b['module']*(1 if full else .75)/2
   assert min(far-pitch)>.10,(k,level,n,min(far-pitch),sum(far>pitch+.1))
 report.append(dict(file=path.name,n=len(plan),g=a['filaments'][0]['total_used_g'],sec=a['total_predication'],teeth=per,heights=heights,log_diagnostics=diagnostics))
 print(path.name,'OK',len(plan),per,flush=True)
assert len(report)==len(P) and len(set(allkeys))==len(allkeys)==176
assert not [k for k in d if d[k]['group']=='main' and k not in allkeys]
assert teeth==2385
print('Total',teeth,round(sum(a['g'] for a in report),2),'g',round(sum(a['sec'] for a in report)/3600,3),'h')
json.dump(report,open(src/'report.json','w'),indent=1)
