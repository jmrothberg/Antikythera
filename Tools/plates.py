import rectpack as rp, numpy as np, json,zipfile,trimesh as tm, csv
from pathlib import Path
from xml.sax.saxutils import escape
from math import ceil
from shapely.geometry import Polygon,box
import os
os.chdir(Path(__file__).resolve().parents[1])
data=json.load(open('Assembly.json'));parts=data['parts']
outdir=Path('Plates')
def margin(a):
 return 7 if a['h']>=18 or a['role']=='arbor' else 2.8
def pack(keys,limit=246):
 packer=rp.newPacker(rotation=True,pack_algo=rp.MaxRectsBssf,sort_algo=rp.SORT_AREA)
 for key in keys:
  a=parts[key];w,h=[ceil((x+2*margin(a))*10) for x in a['xy']]
  packer.add_rect(w,h,rid=key)
 packer.add_bin(limit*10,limit*10,count=40);packer.pack()
 assert len(packer.rect_list())==len(keys)
 for bin in packer:
  result=[]
  for r in bin:
   a=parts[r.rid];w,h=a['xy'];rot=90 if (r.width-r.height)*(w-h)<0 else 0
   x,y=(r.x+r.width*.5)/10,(r.y+r.height*.5)/10
   result.append([r.rid,x,y,rot])
  center=np.array([max(f.x+f.width for f in bin),max(f.y+f.height for f in bin)])/20
  vals=[]
  for orient in [0,90,180,270]:
   mat=np.linalg.matrix_power([[0,-1],[1,0]],orient//90)
   for dx in [0,2,4]:
    for dy in [0,3,5]:
     plate=[]
     for key,x,y,rot in result:
      p,q=mat@([x,y]-center)+[128+dx,128+dy]
      deg=(rot+orient)%360; w,h=parts[key]['xy']
      if deg%180:w,h=h,w
      if min(p-w/2,q-h/2,256-p-w/2,256-q-h/2)<3:break
      if p-w/2<20 and q-h/2<30:
       mesh=tm.load(parts[key]['file'])
       mesh.apply_transform(tm.transformations.rotation_matrix(np.deg2rad(deg),[0,0,1]))
       pts=mesh.vertices[:,:2]+[p,q]
       if any((pts[:,0]<20)&(pts[:,1]<30)):break
      plate.append([key,round(p,3),round(q,3),deg])
     if len(plate)==len(result):vals.append(plate)
  if not vals:
   if len(result)==1:
    print('oversize corner',result)
    raise ValueError(result)
   yield from pack([k[0] for k in result],limit-6)
  else: yield vals[0]
def make(name,plate):
 inner=[];items=[]
 for j,(key,x,y,deg) in enumerate(plate,1):
  a=parts[key];m=tm.load(a['file']);m.apply_transform(tm.transformations.rotation_matrix(np.deg2rad(deg),[0,0,1]))
  v=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(v) for v in m.vertices)
  t=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)
  inner.append(f'<object id="{j}" type="model" name="{key}"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
  items.append(f'<item objectid="{j}" transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"/>')
 with zipfile.ZipFile(outdir/(name+'.3mf'),'w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
  z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model','<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">'+name+'</metadata><resources>'+''.join(inner)+'</resources><build>'+''.join(items)+'</build></model>')
plates={}
for title,ids in [('Fit',[k for k,a in parts.items() if a['group']=='test']),('Frame',[k for k,a in parts.items() if a['role']=='frame']),('Wheels',[k for k,a in parts.items() if a['role']=='wheel']),('Display',[k for k,a in parts.items() if a['role'] in ['dial','slider','hand'] and a['group']=='main']),('Shafts',[k for k,a in parts.items() if a['role'] in ['arbor','tie']]),('Spacing',[k for k,a in parts.items() if a['role'] in ['spacer','post']])]:
 for plate in pack(ids):
  name='%02d_%s'%(len(plates),title)
  plates[name]=plate;print(name,len(plate),flush=True)
  make(name,plate)
for n in [355,365]:
 k='scale'+str(n);name='Option_'+str(n);plates[name]=[[k,128,128,0]];make(name,plates[name])
assert sorted(k for ls in plates.values() for k,*_ in ls)==sorted(parts)
json.dump(plates,open('Plates/layout.json','w'),indent=1)
