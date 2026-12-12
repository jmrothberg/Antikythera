from build import *
from kinematics import solve,transform
import struct,gzip,base64,subprocess
palette=dict(frame='29484b',steel='b6bbaf',blue='357e82',gold='e5b366',bronze='b57a45',moon='d8daca',copper='c97d50',red='dc573b',dark='233a3e',phase='ffeed4',dial='c79453')
chunks=bytearray()
gl=dict(asset={'version':'2.0','generator':'Antikythera | field model 01'},scene=0,scenes=[dict(nodes=[])],nodes=[],materials=[],meshes=[],accessors=[],bufferViews=[],animations=[dict(name='One model year • 60 s',channels=[],samplers=[])])
def acc(a,t,typ=5126,b=False):
 a=np.array(a,dtype='<f4' if typ==5126 else '<u4')
 d=dict(bufferView=len(gl['bufferViews']),componentType=typ,count=len(a),type=t)
 if b:d.update(min=np.atleast_1d(a.min(0)).tolist(),max=np.atleast_1d(a.max(0)).tolist())
 gl['accessors'].append(d);gl['bufferViews'].append(dict(buffer=0,byteOffset=len(chunks),byteLength=a.nbytes))
 chunks.extend(a.tobytes());return len(gl['accessors'])-1
for k,he in palette.items():
 rgba=[(x/255)**2.2 for x in bytes.fromhex(he)]+[1.]
 gl['materials'].append(dict(name=k,pbrMetallicRoughness=dict(baseColorFactor=rgba,metallicFactor=.47,roughnessFactor=.38)))
times=np.linspace(0,1,721);angles=[solve(t) for t in times];timeid=acc(times*60,'SCALAR',b=True)
def channel(target,path,array):
 a=gl['animations'][0];sam=len(a['samplers'])
 a['samplers'].append(dict(input=timeid,output=acc(array,'VEC4' if path=='rotation' else 'VEC3'),interpolation='LINEAR'))
 a['channels'].append(dict(sampler=sam,target=dict(node=target,path=path)))
for i,key in enumerate(main):
 a=parts[key];m=geo[key];gl['scenes'][0]['nodes'].append(i)
 g=dict(name=key,primitives=[dict(attributes=dict(POSITION=acc(m.vertices/1000,'VEC3',b=True)),indices=acc(m.faces.flatten(),'SCALAR',5125),material=list(palette).index(a['color']))])
 if key=='Input':
  tint=np.ones_like(m.vertices)
  tint[np.abs(m.vertices[:,2]-.88)<.001]=.045
  g['primitives'][0]['attributes']['COLOR_0']=acc(tint,'VEC3')
 gl['meshes'].append(g)
 gl['nodes'].append(dict(mesh=i,name=key,translation=[a[k]/1000 for k in ['x','y','z']],extras={'axis':a['axis'],'part':key,**({'operation':'Manual drive on Bcore. Turn clockwise from the front. No spring.'} if key=='Input' else {})}))
 if a['axis']=='fix':continue
 seq=np.array([transform(a,w,t) for t,w in zip(times,angles)])
 if np.ptp(seq[:,:3],axis=0).max()>1e-7:channel(i,'translation',seq[:,:3]/1000)
 q=seq[:,3]/2;channel(i,'rotation',np.array([np.zeros(len(q)),np.zeros(len(q)),np.sin(q),np.cos(q)]).T)
gl['buffers']=[dict(byteLength=len(chunks))]
hdr=json.dumps(gl,separators=(',',':')).encode();hdr+=b' '*(-len(hdr)%4)
obj=struct.pack('<4sIIII',b'glTF',2,28+len(hdr)+len(chunks),len(hdr),0x4E4F534A)+hdr+struct.pack('<II',len(chunks),0x004E4942)+chunks
open('Antikythera.glb','wb').write(obj)
# Store compact exact geometry for offline viewer, including alternate rings
blob=bytearray();data=json.load(open('Assembly.json'))
for k,a in data['parts'].items():
 if a['group']=='test':continue
 m=geo[k];a.update(offset=len(blob),nv=len(m.vertices),nf=len(m.faces))
 blob+=m.vertices.astype('<f4').tobytes()+m.faces.astype('<u4').tobytes()
data['plates']={k:title for title,items in json.load(open('Plates/layout.json')).items() for k,*_ in items}
from PIL import Image
data['images']={}
for n in ['raw1','raw151','raw305','tiff297','tiff310','tiff324','tiff351','tiff355','tiff382','tiff405','tiff425']:
 im=Image.open(('../' if second else '')+'Evidence/'+n+'.png');im.thumbnail((1400,1400));buf=io.BytesIO();im.convert('L').save(buf,'JPEG',quality=91)
 data['images'][n]='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
open('tmp/data.js','w').write('const D='+json.dumps(data,separators=(',',':'))+';const B64="'+base64.b64encode(gzip.compress(blob,5)).decode()+'";')
