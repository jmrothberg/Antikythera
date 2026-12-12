"""Build and re-slice H2C projects from the primary Antikythera solids."""
from build import *
from PIL import Image,ImageDraw
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, re, pickle,xml.etree.ElementTree as ET
full='--full' in sys.argv
scale=1 if full else .75
P=json.load(open('Tools/H2C-full.json' if full else 'Tools/H2C-layout.json'))
titles=['01_Fit_and_bridges','02_Deck_and_shafts','03_Front_and_readers','04_Metonic_and_main_wheel','05_Carrier_and_calendar','06_Saros_and_zodiac']
colors=['#AD7944','#4F7774','#AF8144','#BF8E4B','#B77946','#C99957']
if full:
 titles=['%02d_%s'%(i+1,k) for i,k in enumerate('Fit_and_return Deck_and_shafts Middle_and_spacers Face_and_pointers Deck_center Keystone_and_deck Main_wheel Carrier Calendar Metonic Zodiac Saros'.split())]
 colors*=2
work=Path('tmp/full' if full else 'tmp/h2c').resolve();out=Path('H2C','100%' if full else '75%').resolve()
for p in [work,out]:p.mkdir(exist_ok=True,parents=True)
bb=Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL')
exe=bb.parent.parent.parent/'MacOS/BambuStudio'
def preset(folder,name):
 d=json.load(open(bb/folder/(name+'.json')))
 if 'inherits' in d:
  p=preset(folder,d.pop('inherits'))
 else:p={}
 for include in d.pop('include',[]):
  template=preset(folder,include)
  p.update({k:v for k,v in template.items() if k not in ('name','instantiation','type','from')})
 p.update(d)
 return p
def settings():
 X=preset('machine','Bambu Lab H2C 0.4 nozzle')
 X.update(extruder_nozzle_count=['1','1'],extruder_nozzle_diameter=['0.4','0.4'],extruder_nozzle_volume_type=['Standard','Standard'],extruder_nozzle_slot=['0','0'],filament_map=['1'],filament_nozzle_map=['1'])
 F=preset('filament','Generic PLA @BBL H2C 0.4 nozzle')
 assert X['name'] in F['compatible_printers']
 for k,d in [('X',X),('F',F)]:json.dump(d,open(work/(k+'.json'),'w'))
 for i in range(len(P)):
  a=preset('process',('0.12' if i==2 else '0.16')+'mm High Quality @BBL H2C')
  assert X['name'] in a['compatible_printers']
  a.update(wall_loops='4',sparse_infill_density='22%',wall_generator='arachne',brim_type='no_brim',elefant_foot_compensation='0.12',enable_support='0',enable_prime_tower='0',curr_bed_type='Textured PEI Plate',layer_height='0.10' if i==2 else '0.15',initial_layer_print_height='0.20' if i==2 else '0.15',initial_layer_line_width='0.42',print_sequence='by layer')
  for k,s in [('initial_layer_speed',25),('outer_wall_speed',40),('inner_wall_speed',65 if i==1 else 95),('outer_wall_acceleration',800 if i==1 else 1250)]:
   a[k]=[str(s)]*len(a[k])
  if i==1:a.update(brim_type='outer_only',brim_width='3.5',brim_object_gap='0.10')
  if full and i!=2:a.update(layer_height='0.16',initial_layer_print_height='0.16')
  json.dump(a,open(work/('P%d.json'%i),'w'))
def component(k):
 if full:return pose(k),parts[k]['bore'],solids[k],geo[k].bounds.mean(0)[:2]
 # Apply XY fit allowances to the model before a single 3-axis reduction.
 # Original absolute radial play = original hole minus shaft radius.
 a=parts[k];h=a['h'];body=solids[k].translate([-a['x'],-a['y'],-a['z']])
 cuts=[];bore=0
 def cut(p,r,gap,z=-1,ct=h+2):
  rad=r+gap/scale
  cuts.append(ext(c(rad,p),ct,z))
  return rad*2*scale
 if a['bore']>0:
  b=a['bore']/2
  r={7.12:7,7.22:7,4.12:4,4.22:4,3.62:3.5,3.68:3.5,3.64:3.5,2.62:2.5,5.72:5.5,3.47:3.25,3.36:3.25,7.14:7,4.14:4,7.24:7,2.64:2.5}[round(b,2)]
  bore=cut([0,0],r,b-r)
 if k=='k1':cut([18,0],1.65,.13)
 if k=='k2':cuts.append(ext(bar([15.45,0],[20.55,0],1.65+.29/scale),h+2,-1))
 if k=='e4':cut([50,0],5.5,.15)
 if k=='Moon':cut([0,40],2.5,.25)
 if k.startswith('Reader'):cuts.append(ext(bar([0,80],[0,113],1.68+.27/scale),h+2,-1))
 if a['role']=='frame':
  axes0={'Face':'ASTB','Middle':'ASTBCDLM','Return':'CDLMBE','Deck':'DMNOPQFGHIE','Keystone':'E'}
  fr=k.rstrip('123')
  for ax in axes0[fr]:
   r=(7 if fr in ['Face','Middle','Deck'] else 4) if ax in 'BE' else 3.5
   cut(xyz[ax],r,.24 if r==7 else .22)
  for p in (R+RN+RG if fr=='Deck' else R):cut(p,3.5,.16)
 if k.startswith('Spiral'):
  p=N if k=='SpiralN' else G
  for ax in ('NOPQ' if k=='SpiralN' else 'GFHI'):cut(xyz[ax]-p,3.5,.22)
  for q in (RN if k=='SpiralN' else RG):cut(q-p,3.5,.18,-.4,3)
 if k=='gauge':
  for x,r,g in zip([-37,-22,-6,12,32],[3.5,3.5,4,7,7],[.12,.22,.22,.12,.24]):cut([x,8],r,g)
  cuts.append(ext(bar([-37,-8],[-16,-8],1.65+.29/scale),h+2,-1))
 if k=='testBed':
  for y in [0,40]:cut([0,y],4,.12)
 if cuts:body-=mf.Manifold.batch_boolean(cuts,mf.OpType.Add)
 body=body.scale([scale]*3)
 assert len(body.decompose())==1,k
 m=mesh(body);assert m.is_volume,k
 assembled=body.translate([scale*a[v] for v in ['x','y','z']])
 center=m.bounds.mean(0)[:2]
 if a['flip']:m.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]))
 m.apply_translation(np.r_[-m.bounds.mean(0)[:2],-m.bounds[0,2]])
 return m,bore,assembled,center
def footprint(m):
 s=mf.Manifold(mf.Mesh(m.vertices.astype('f'),m.faces.astype('uint32')))
 rings=sorted([Polygon(x).buffer(0) for x in s.slice(.08).to_polygons()],key=lambda x:-x.area)
 return rings[0]-sh.union_all(rings[1:])
def geometry():
 ids=[k for v in P for k,*_ in v]
 assert len(ids)==len(set(ids)) and set(ids)==set(main)|{'gauge','testBed','test0','test1','test2','test3','test4','testPeg'}
 model={};summary={};footprints={};assembled={}
 for k in ids:
  m,bore,solid,center=component(k)
  model[k]=m;assembled[k]=solid
  footprints[k]=footprint(m)
  a=parts[k]
  summary[k]=dict(bore=bore,od=a.get('od',0)*scale,h=a['h']*scale,z=a['z']*scale,x=a['x']*scale,y=a['y']*scale,center=list(center),volume=m.volume)
 for i,j in combinations(main,2):
  a,b=assembled[i],assembled[j];u=a.bounding_box();v=b.bounding_box()
  if all(min(u[l+3],v[l+3])-max(u[l],v[l])>.0001 for l in range(3)):
   vol=(a^b).volume()
   assert vol<.0001,(i,j,vol)
 pickle.dump(footprints,open(work/'foot.p','wb'));json.dump(summary,open(work/'sizes.json','w'),indent=1)
 for i,plate in enumerate(P):
  inner=[];items=[];shapes=[]
  for j,(k,x,y,ang) in enumerate(plate,1):
   m=model[k].copy();m.apply_transform(tm.transformations.rotation_matrix(radians(ang),[0,0,1]))
   v=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(w) for w in m.vertices)
   t=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(f) for f in m.faces)
   inner.append(f'<object id="{j}" type="model" name="{k}"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
   items.append(f'<item objectid="{j}" transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"/>')
   s=shift(rotate(footprints[k],ang,origin=(0,0)),x,y)
   shapes.append(s)
  minspace=min(a.distance(b) for a,b in combinations(shapes,2))
  margin=sh.union_all(shapes).distance(box(25,0,325,320).boundary)
  assert minspace>=(8 if i==1 else 4.0) and margin>=4.9 and all(box(25,0,325,320).contains(q) for q in shapes),(i,margin,minspace)
  print('Spacing',i+1,minspace,margin,flush=True)
  with zipfile.ZipFile(work/(titles[i]+'.3mf'),'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
   with zipfile.ZipFile('Plates/00_Fit.3mf') as orig:
    for n in ['[Content_Types].xml','_rels/.rels']:z.writestr(n,orig.read(n))
   z.writestr('3D/3dmodel.model','<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">'+titles[i]+'</metadata><resources>'+''.join(inner)+'</resources><build>'+''.join(items)+'</build></model>')
def thumb(i):
 S=pickle.load(open(work/'foot.p','rb'))
 im=Image.new('RGB',(1320,1320),'#122932');pen=ImageDraw.Draw(im)
 for k,x,y,a in P[i]:
  s=shift(rotate(S[k],a,origin=(0,0)),x,y)
  for j,loop in enumerate([s.exterior,*s.interiors]):
   pen.polygon([(u*4,1300-v*4) for u,v in loop.coords],fill=('#122932' if j else {'wheel':'#E7B777','frame':'#7FBEAF','dial':'#C48450'}.get(parts[k]['role'],'#F8E4BC')))
 return im
def project(i):
 name=titles[i];q=work/name;q.mkdir(exist_ok=True)
 def run(stage,cmd):
  with open(q/(stage+'.log'),'w') as log:
   r=subprocess.run([str(exe),'--debug','2','--arrange','0','--orient','0','--outputdir',str(q),*cmd],stdout=log,stderr=subprocess.STDOUT,timeout=420)
  assert r.returncode==0,(i,stage,(q/(stage+'.log')).read_text()[-500:])
 run('export',['--export-3mf','project.3mf','--load-settings',str(work/'X.json')+';'+str(work/('P%d.json'%i)),'--load-filaments',str(work/'F.json'),str(work/(name+'.3mf'))])
 f=out/(name+'.3mf')
 with zipfile.ZipFile(q/'project.3mf') as src,zipfile.ZipFile(q/'candidate.3mf','w',zipfile.ZIP_DEFLATED,compresslevel=5) as dest:
  for path in src.namelist():
   if path in ('Metadata/plate_1.png','Metadata/plate_1_small.png','Metadata/plate_no_light_1.png'):continue
   raw=src.read(path)
   if path=='Metadata/project_settings.config':
    s=json.loads(raw);s['filament_colour']=[colors[i]]
    standard=preset('process',s['print_settings_id'])
    process=json.load(open(work/('P%d.json'%i)))
    diff=sorted(k for k in process if k!='curr_bed_type' and standard.get(k)!=process[k])
    s['different_settings_to_system']=[';'.join(diff),'filament_colour','']
    raw=json.dumps(s,indent=4)
   if path=='Metadata/model_settings.config':
    m=ET.fromstring(raw);plate=m.find('plate')
    plate.find("metadata[@key='plater_name']").set('value',name.replace('_',' '))
    # Studio may serialize per-object settings asynchronously. Match build IDs.
    items=sorted(m.findall('object'),key=lambda obj:int(obj.get('id')))
    m[:]=items+[o for o in m if o.tag!='object']
    assert [e.find("metadata[@key='name']").get('value') for e in m.findall('object')]==[o[0] for o in P[i]]
    if i==0:
     for obj in m.findall('object'):
      if obj.find("metadata[@key='name']").get('value') in ('test0','test1','test2','test3','testPeg'):
       for k,v in [('brim_type','outer_only'),('brim_width','2'),('brim_object_gap','0.1')]:obj.insert(2,ET.Element('metadata',key=k,value=v))
    if not plate.findall('model_instance'):
     for j,obj in enumerate(m.findall('object')):
      inst=ET.SubElement(plate,'model_instance')
      for key,val in [('object_id',obj.get('id')),('instance_id','0'),('identify_id',str(8+4*j))]:ET.SubElement(inst,'metadata',key=key,value=val)
    raw=ET.tostring(m,encoding='UTF-8',xml_declaration=True)
   dest.writestr(path,raw)
  im=thumb(i)
  for path,w in [('plate_1',512),('plate_1_small',128),('plate_no_light_1',512)]:
   buf=io.BytesIO();im.resize((w,w),Image.Resampling.LANCZOS).save(buf,format='PNG');dest.writestr('Metadata/'+path+'.png',buf.getvalue())
 (q/'candidate.3mf').replace(f)
 print('Exported',f.name,flush=True)
 run('slice',['--slice','0',str(f)])
 r=json.load(open(q/'result.json'));a=r['sliced_plates'][0]
 print(name,len(P[i]),a['filaments'][0]['total_used_g'],a['total_predication']/3600,a['warning_message'],flush=True)
if __name__=='__main__':
 settings()
 if 'fast' not in sys.argv:geometry()
 with ThreadPoolExecutor(2) as pool:list(pool.map(project,range(len(P))))
