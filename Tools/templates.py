from pathlib import Path
exec(open(Path(__file__).with_name('docs.py')).read())
import trimesh as tm, numpy as np
start('Templates')
def paper(tag,title,note):
 global num
 if num:canvas.showPage()
 num+=1;canvas.setPageSize((297*mm,420*mm))
 canvas.saveState();canvas.scale(mm,mm)
 txt(16,400,"JONATHAN ROTHBERG'S 2026 ANTIKYTHERA",'bold',3.1,teal);txt(281,400,'%s     /     %02d'%(tag,num),'bold',3.1,copper,'right')
 rule(16,395,281,395,teal,.25);txt(16,378,title,'serif',8.3)
 for i,s in enumerate(simpleSplit(note,'body',4,262)):txt(16,366-5.7*i,s,'body',4,grey)
 txt(16,31,'A3     /     PRINT AT 100%     /     VERIFY THIS 100 mm LINE BEFORE USING AS A PATTERN','bold',3,teal)
 rule(16,24,116,24,ink,.35);rule(16,22,16,26,ink,.35);rule(116,22,116,26,ink,.35)
 txt(281,24,'12 DEC 2026     /     MEASUREMENTS IN MILLIMETRES','bold',3,grey,'right')
def closepaper():canvas.restoreState()
def circle(x,y,r,color=ink,w=.2):
 canvas.setLineWidth(w);canvas.setStrokeColor(HexColor(color));canvas.circle(x,y,r)
def radial(t,r,s,size=2,col=ink):
 canvas.saveState();canvas.rotate(-t);txt(0,r-size*.33,s,'bold',size,col,'center');canvas.restoreState()
for name,numc,turn in [('Metonic',235,5),('Saros',223,4)]:
 paper('DIAL TRANSFER',name+'  /  '+str(numc)+' lunar months','Place the zero line at the top. The two fine spiral lines enclose the open groove. Cut the channel and the bearing holes completely clear or transfer individual marks. S and L mark solar and lunar possibilities. Lowercase letters indicate inferred readings. A question mark indicates a disputed solar reading.')
 canvas.translate(148.5,211);circle(0,0,116);circle(0,0,78);circle(0,0,17)
 for j in [-1.74,1.74]:
  p=canvas.beginPath()
  for i in range(360*turn+1):
   r=81+31*i/(turn*360)+j;a=radians(i);(p.moveTo if i==0 else p.lineTo)(r*sin(a),r*cos(a))
  canvas.setStrokeColor(HexColor(grey));canvas.setLineWidth(.12);canvas.drawPath(p)
 for i in range(numc):
  a=360*i*turn/numc;r=81+31*i/numc
  canvas.saveState();canvas.rotate(-a);rule(0,r-4.25,0,r-1.8,ink,.16);canvas.restoreState()
  sym=d['ep'].get(str(i+1),'') if turn==4 else ''
  radial(a+180*turn/numc,r-3.02,str(i+1)+' '+sym,2.1 if turn==4 else 1.96,copper if sym else ink)
 for ax in ('NOPQ' if turn==5 else 'GFHI'):
  x,y1=np.subtract(axes[ax],axes['N' if turn==5 else 'G'])
  circle(x,y1,4)
  if ax in 'OQI':
   canvas.saveState();canvas.translate(x,y1);circle(0,0,14)
   k=3 if ax=='I' else 4
   for j in range(k):
    angle=(1 if ax!='O' else -1)*360/k
    radial((j+.5)*angle,10,(['0','+8','+16'][j] if ax=='I' else str(j+1)),3)
    canvas.saveState();canvas.rotate(-j*angle);rule(0,5,0,14,ink,.2);canvas.restoreState()
   txt(0,-18,{'O':'GAMES','Q':'CALLIPPIC','I':'EXELIGMOS'}[ax],'bold',3.3,teal,'center');canvas.restoreState()
 txt(0,51,name.upper(),'serif',8,teal,'center');txt(0,43,'%s TURNS    /    %s MONTHS'%(turn,numc),'bold',3.2,ink,'center')
 txt(0,-57,'RESET AT THE LAST CELL','bold',3.1,copper,'center')
 closepaper()
for count in [354,355,365]:
 paper('DIAL TRANSFER','Front  /  %d equal marks'%count,'View from the front. Use one outer ring only. These are test divisions, independent of the year ratio. Cut the two annuli separately. The inner phase disk reads against the outward direction of the Moon arm. The 36 ticks of the separate node scale are a comparison aid.')
 canvas.translate(148.5,211)
 for r in (94,108,109,117):circle(0,0,r)
 for n,r in [(360,108),(count,117),(36,22)]:
  canvas.saveState()
  if n==36:canvas.translate(45,0);circle(0,0,22);circle(0,0,8)
  for j in range(n):
   canvas.saveState();canvas.rotate(-360*j/n);rule(0,r,0,r-(4 if j%10==0 else 2.6 if j%5==0 else 1.6),ink,.23);canvas.restoreState()
   if n==count and j%10==0 and j<n-4:radial(360*j/n,111.4,str(j),2.3)
   if n==36 and j%3==0:radial(360*j/n,14.2,str(10*j),2.15)
  canvas.restoreState()
 for j,w in enumerate('ARIES TAURUS GEMINI CANCER LEO VIRGO LIBRA SCORPIO SAGITTARIUS CAPRICORN AQUARIUS PISCES'.split()):radial(j*30+15,99,w,4)
 canvas.translate(-32,0);canvas.setFillColor(HexColor(ink));canvas.wedge(-15,-15,15,15,0,180,stroke=0,fill=1);circle(0,0,15);circle(0,0,2.7,copper)
 for j,w in enumerate(['NEW','FIRST','FULL','LAST']):radial(-90*j,10,w,2.4,white if j==0 else copper if j%2 else ink)
 closepaper()
def footprint(spec,folder='',stroke=ink,fill=False):
 m=tm.load(folder+spec['file']);v=m.vertices
 # At print-bed level every body has one continuous base. Trace its boundary.
 f=m.faces[(abs(v[m.faces,2])<1e-4).all(axis=1)]
 es=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);unique,ct=np.unique(np.sort(es,axis=1),axis=0,return_counts=True)
 ends={}
 for a,b in unique[ct==1]:
  ends.setdefault(a,[]).append(b);ends.setdefault(b,[]).append(a)
 path=canvas.beginPath()
 while ends:
  a=next(iter(ends));path.moveTo(*v[a,:2])
  while a in ends:
   b=next(t for t in ends.pop(a) if t in ends) if any(t in ends for t in ends[a]) else None
   if b is None:ends.pop(a,None);break
   a=b;path.lineTo(*v[a,:2])
  path.close()
 canvas.setStrokeColor(HexColor(stroke));canvas.setLineWidth(.17);canvas.setFillColor(HexColor('#E7F2EF'));canvas.drawPath(path,stroke=1,fill=int(fill),fillMode=0)
# Actual-size alignment sheets. Print coordinates of each part are bounding-box centred.
from build import geo
for ids in [['Face1','Face2'],['Middle1','Middle2'],['Deck1','Deck2'],['Deck2','Deck3']]:
 a,b=ids;lo=np.minimum(geo[a].bounds[0,:2],geo[b].bounds[0,:2]);up=np.maximum(geo[a].bounds[1,:2],geo[b].bounds[1,:2]);size=up-lo
 paper('FRAME REGISTRATION',a+'  +  '+b,'Rear view. Line the two parts up on the solid outlines. Keep the joint flat and clear the bearing holes. Use the through-rods as aligners. Keep adhesive away from the shafts. When the full frame is longer than the page, only the region around the joint is drawn.')
 theta=90 if size[0]>260 else 0
 canvas.translate(148.5,204);canvas.rotate(theta)
 clip=canvas.beginPath();clip.rect(-149 if theta else -130,-130 if theta else -148,298 if theta else 260,260 if theta else 296);canvas.clipPath(clip,stroke=0)
 centre=(up+lo)/2
 if a=='Deck1':centre[1]=-113
 if a=='Deck2':centre[1]=99
 canvas.translate(*(-centre))
 for k,col in [(a,teal),(b,copper)]:
  canvas.saveState();canvas.translate(*geo[k].bounds.mean(0)[:2]);footprint(parts[k],stroke=col);canvas.restoreState()
 for k in axes:
  if k not in 'KJU':txt(axes[k][0],axes[k][1]-.9,k,'bold',2.6,ink,'center')
 closepaper()
for folder in ['','Variant228/']:
 data=json.load(open(folder+'Assembly.json'))['parts'];layout=json.load(open(folder+'Plates/layout.json'))
 for name,items in layout.items():
  if folder and 'Wheels' not in name:continue
  paper('PLATE MAP    /    '+('228T' if folder else '229T' if 'Wheels' in name else 'BOTH KITS'),name.replace('_','  /  '),'View from above, with the front of the build plate at the bottom. Identify each part before you remove it. Brims are omitted. The contours show the bottom layer. Read a crowded label against the corresponding XY location in Plates/layout.json.')
  canvas.translate(20.5,75);rect(0,0,18,28,'#F4E1D4')
  for i in range(0,257,32):
   rule(i,0,i,256,'#CFDCD8',.15);rule(0,i,256,i,'#CFDCD8',.15)
   txt(i,-4,str(i),'body',2.5,grey,'center');txt(-2,i,str(i),'body',2.5,grey,'right')
  for k,x,q,deg in items:
   canvas.saveState();canvas.translate(x,q);canvas.rotate(deg);footprint(data[k],folder,teal,True);canvas.restoreState()
  for k,x,q,deg in items:
   fs=2.36 if len(items)>23 else 3.15;tw=fm.stringWidth(k,'bold',fs);rect(x-tw/2-.45,q-.68*fs,tw+.9,1.35*fs,'#FCFBF8');txt(x,q-fs*.32,k,'bold',fs,ink,'center')
  closepaper()
canvas.save()
