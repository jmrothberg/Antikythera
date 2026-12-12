"""Antikythera field model. All lengths mm. Seen from the rear, +Z toward observer."""
import numpy as np, trimesh as tm, manifold3d as mf
import shapely as sh
from shapely.geometry import Point,LineString,Polygon,box
from shapely.affinity import rotate,translate
from shapely.ops import unary_union as union
from math import *
from pathlib import Path
from itertools import combinations
import csv,json,io,zipfile,os,sys
root=Path(__file__).resolve().parents[1];os.chdir(root)
second=root.name=='Variant228'
for p in ['Parts','Plates','Validation','tmp','Variants']:Path(p).mkdir(exist_ok=True)
def v(a):return np.array([cos(radians(a)),sin(radians(a))])
def intersect(a,b,r,s,sign=1):
 u=b-a;d=np.linalg.norm(u);x=(r*r-s*s+d*d)/(2*d)
 return a+(u*x+sign*np.array([-u[1],u[0]])*sqrt(r*r-x*x))/d
B=np.zeros(2);E=B+[0,-40];L=v(150)*53.55;C=v(0)*53.55
D=intersect(E,C,83.475,37.8,-1); M=intersect(E,L,125,78.225,-1)
N=M+[0,40.8];F=E+[0,-120.5];G=F+[0,-46.2]
O=N+[-64.35,0]; Q=N+[64.35,0];P=intersect(N,Q,45,43.2)
I=G+[-64.35,0];H=intersect(G,I,46,43.125)
A=B+[-138.5,0];S=A+[0,60];T=S+[0,39]
K=E+[50,0];J=K+[2.0625,0];U=B+[0,40]
xyz=dict(B=B,E=E,L=L,C=C,D=D,M=M,N=N,F=F,G=G,O=O,Q=Q,P=P,I=I,H=H,A=A,S=S,T=T,K=K,J=J,U=U)
for k in xyz:print(k,xyz[k].round(3))
def c(r,p=(0,0),res=None):
 return Point(p).buffer(r,quad_segs=res or max(14,int(2.4*sqrt(r))))
def bar(a,b,r):return LineString([a,b]).buffer(r,quad_segs=14)
def ext(shape,h,z=0):
 if shape.geom_type!='Polygon':raise ValueError(str(shape)[:120])
 shape=sh.orient_polygons(shape.simplify(.0005,preserve_topology=True))
 loops=[np.array(r.coords[:-1]) for r in [shape.exterior,*shape.interiors]]
 return mf.CrossSection(loops).extrude(h).translate([0,0,z])
def mesh(s):
 m=s.to_mesh();return tm.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
def shift(s,x,y):return translate(s,xoff=x,yoff=y)
def pol(r,t):return [r*cos(t),r*sin(t)]
def gear(n,m,clock=0,thin=.16):
 # 22.5 degree pressure angle, 0.90m addendum; tangential tooth thickness reduction in mm
 pa=radians(22.5);r=n*m/2;rb=r*cos(pa);rr=r-1.30*m;ra=r+.90*m
 def half(s):
  u=acos(min(1,rb/s))
  return pi/(2*n)-thin/(2*r)+tan(pa)-pa-tan(u)+u
 radii=np.linspace(max(rr,rb),ra,9)
 pts=[]
 for t in clock+np.arange(n)*tau/n:
  flank=[(a,half(a)) for a in radii]
  if rb>rr:flank.insert(0,(rr,half(rb)))
  pts.extend(pol(a,t-b) for a,b in flank);pts.extend(pol(a,t+b) for a,b in flank[::-1])
  pts.append(pol(rr,t+pi/n))
 return Polygon(pts)
def lighten(s,r,k,web=5,hub=14):
 if k==0:return s
 cut=c(r-6)-c(hub)
 for j in range(k):cut=cut-bar([0,0],(r+1)*v(j*360/k+45),web)
 return s-cut.buffer(-2).buffer(2)
parts={};solids={};geo={};pairs=[];wheels={};extras={}
def add(id,p,z,h,s,role,axis='fix',color='bronze',desc='',bore=0,fit='',flip=False,group='main',**meta):
 assert id not in parts
 try:body=ext(s,h) if not isinstance(s,mf.Manifold) else s
 except:print('ERROR',id);raise
 assert len(body.decompose())==1,(id,len(body.decompose()))
 m=mesh(body); assert m.is_volume,(id,m.is_watertight,m.volume)
 spec=dict(id=id,x=float(p[0]),y=float(p[1]),z=z,h=h,role=role,axis=axis,color=color,description=desc,bore=bore,fit=fit,flip=flip,group=group,**meta)
 parts[id]=spec;geo[id]=m;solids[id]=body.translate([*p,z])
def wheel(id,p,z,n,m,ax,cl=0,bore=3.62,color='bronze',spokes=0,hyp='inferred',fit='bond',**kw):
 s=gear(n,m,cl)-c(bore)
 if spokes:s=lighten(s,n*m/2,spokes,web=6 if id=='b1' else 4,hub=17)
 if id=='k1':s=s-c(1.78,[18,0])
 if id=='k2':s=s-bar([15.45,0],[20.55,0],1.94)
 if id=='e4':s=(s|c(10,[50,0]))-c(5.65,[50,0])
 wheels[id]=s
 add(id,p,z,4,s,'wheel',ax,color,hyp,bore*2,fit,teeth=n,module=m,clock=cl,**kw)
def pair(z,a,b,m,ca='bronze',cb='gold'):
 i,p,n,ax,*opt=a;j,q,l,bx,*opt2=b
 assert abs(np.linalg.norm(p-q)-(n+l)*m/2)<.00001,(i,j,np.linalg.norm(p-q))
 direction=atan2(*(q-p)[::-1])
 # at common radial line the sum of the two tooth phases is half a turn
 cl=(direction*(n+l)+pi*l-pi)/l
 cl=(cl+pi/l)%(tau/l)-pi/l
 wheel(i,p,z,n,m,ax,0,color=ca,**(opt[0] if opt else {}))
 wheel(j,q,z,l,m,bx,cl,color=cb,**(opt2[0] if opt2 else {}))
 pairs.append([i,j])
sun=dict(bore=7.12);est=dict(hyp='proposed restoration');free=dict(bore=7.22,fit='run on E sleeve')
pair(7,('b1',B,228 if second else 229,'year',dict(**sun,spokes=4,hyp='comparison count, four arms')),('a1',A,48,'A',dict(hyp='spur substitute for contrate')),277/276 if second else 1,'gold','blue')
pair(12,('r1',A,63,'A',dict(hyp='Fragment D placement disputed')),('s1',S,34 if second else 57,'S',est),120/97 if second else 1,'blue','blue')
pair(17,('s2',S,61 if second else 56,'S',est),('t1',T,40 if second else 22,'T',est),78/101 if second else 1,'blue','gold')
pair(29,('b2',B,64,'year',sun),('c1',C,38,'C'),1.05,'gold','moon')
# b2 drives a second wheel
cl=(radians(150)*102+37*pi)/38
wheel('l1',L,29,38,1.05,'L',cl,color='copper');pairs.append(['b2','l1'])
pair(33.5,('c2',C,48,'C'),('d1',D,24,'D'),1.05,'moon','moon')
pair(33.5,('l2',L,53,'L'),('m1',M,96,'M',dict(spokes=6)),1.05,'copper','copper')
pair(45,('e1',E,32,'return',dict(bore=4.12)),('b3',B,32,'moon',dict(bore=4.12)),1.25,'moon','moon')
pair(50,('d2',D,127,'D',dict(spokes=6)),('e2',E,32,'mean',sun),1.05,'moon','gold')
pair(62,('m3',M,27,'M',est),('e3',E,223,'carrier',dict(spokes=8,**free)),1,'copper','bronze')
pair(67,('e4',E,188,'carrier',dict(spokes=8,**free)),('f1',F,53,'F'),1,'bronze','copper')
pair(67,('m2',M,15,'M'),('n1',N,53,'N',est),1.2,'copper','gold')
pair(72,('e5',E,50,'mean',sun),('k1',K,50,'K',dict(bore=5.72,fit='free on step')),1,'moon','gold')
pair(77,('e6',E,50,'return',dict(bore=4.12)),('k2',J,50,'J',dict(bore=3.47,fit='free on step')),1.04125,'moon','blue')
pair(72,('f2',F,30,'F'),('g1',G,54,'G'),1.1,'copper','gold')
pair(77,('g2',G,20,'G'),('h1',H,60,'H'),1.15,'gold','copper')
pair(82,('h2',H,15,'H'),('i1',I,60,'I'),1.15,'copper','gold')
pair(72,('n3',N,57,'N',est),('o1',O,60,'O'),1.1,'gold','copper')
pair(77,('n2',N,15,'N',est),('p1',P,60,'P',est),1.2,'gold','copper')
pair(82,('p2',P,12,'P',est),('q1',Q,60,'Q',est),1.2,'copper','gold')
pair(-13,('phaseSun',B,32,'year',dict(**sun,hyp='modern differential')),('phaseMoon',U,32,'phase',dict(bore=2.62,hyp='modern differential')),1.25,'gold','moon')
def tube(id,p,a,b,ro,ri=0,ax='fix',fit='bond',role='arbor',col='steel',**kw):
 s=c(ro)
 if ri:s=s-c(ri)
 add(id,p,a,b-a,s,role,ax,col,'',ri*2,fit,od=2*ro,**kw)
def spacer(id,p,a,b,r,ax,outer=None):
 tube(id,p,a,b,outer or r+2,r+.14,ax,'slip / bond','spacer','dark')
for name,a,b in [('A',.4,27.6),('S',.4,27.6),('T',-6,27.6),('C',22.4,43.6),('D',22.4,60.6),('L',22.4,43.6),('M',22.4,71),('F',55.4,93.6),('G',55.4,105),('N',55.4,105),('O',55.4,98.5),('P',55.4,93.6),('Q',55.4,98.5),('H',55.4,93.6),('I',55.4,98.5)]:
 tube('rod'+name,xyz[name],a,b,3.5,ax=name)
tube('Bpipe',B,-13,33,7,4.22,'year','run on B core')
tube('Bcore',B,-34,49,4,ax='moon')
tube('Epipe',E,50,76,7,4.22,'mean','run on E core')
tube('Ecore',E,38.4,93.6,4,ax='return')
tube('phaseRod',U,-23,-9,2.5,ax='phase')
# Fill axial gaps between gears and bearings. Non-driven spacers need only be captured.
for ax,intervals in dict(A=[(11,12),(16,21.55)],S=[(6.45,12),(16,17)],T=[(6.45,17)],C=[(33,33.5)],L=[(33,33.5)],D=[(44.45,50)],M=[(28.45,33.5),(61.45,62),(66,67)],F=[(61.45,67),(71,72),(76,87.55)],N=[(61.45,67),(71,72),(76,77),(81,87.55),(94.55,101)],G=[(61.45,72),(76,77),(81,87.55),(94.55,101)],P=[(61.45,77),(81,82),(86,87.55)],H=[(61.45,77),(81,82),(86,87.55)],I=[(61.45,82),(86,87.55)],Q=[(61.45,82),(86,87.55)],O=[(61.45,72),(76,87.55)]).items():
 for j,(a,b) in enumerate(intervals):spacer('shim'+ax+str(j+1),xyz[ax],a,b,3.5,ax,5)
for id,p,a,b,r,ax in [('BS1',B,11,21.55,7,'year'),('BS2',B,-9,-5,7,'year'),('BS3',B,33.5,37.55,4,'moon'),('ES1',E,66,67,7.1,'carrier'),('ES2',E,81,87.55,4,'return'),('ES3',E,54,54.55,7,'mean')]:
 spacer(id,p,a,b,r,ax,11 if id=='ES1' else None)
# stepped eccentric journal, pin and cap
add('Kstep',K,67,17,ext(c(5.5),9.5)+ext(c(3.25,[2.0625,0]),7.5,9.5),'arbor','carrier','steel','stepped journal',0,'bond lower 4 mm in e4')
tube('Kpin',K+[18,0],72,81.5,1.65,ax='K',col='red')
tube('Kcap',J,81.65,84,5.3,3.36,'carrier','bond tip','spacer','gold')
# bridge frame 
R=[np.array([x,y]) for x,y in [(-111,-99),(111,-99),(-111,84),(111,55)]]
RN=[N+[x,y] for x,y in [(-90,-37),(90,-37),(-65,60),(65,60)]]
RG=[G+[x,-y] for x,y in [(-90,-37),(90,-37),(-65,60),(65,60)]]
def net(groups,r=7):
 return union([bar(a,b,r) for g in groups for a,b in zip(g,g[1:])])
def holes(d):
 return union([c(rad,p) for p,rad in d])
def frame(id,z,s,bearings,dowels,split=None):
 s=union([s]+[c(r+5,p) for p,r in bearings]+[c(8,p) for p in dowels])-holes(bearings+[(p,3.66) for p in dowels])
 shapes=[s] if split==None else [s.intersection(b) for b in split]
 for j,x in enumerate(shapes):
  add(id+('' if len(shapes)==1 else str(j+1)),B,z,6,x,'frame','fix','frame','bearing plate')
def cutsX(x):return [box(-300,-500,x,500),box(x,-500,300,500)]
r0,r1,r2,r3=R
outline=[r0,r1,r3,r2,r0]
wing=[[A,S,T,r2],[A,r0],[S,r2],[A,[-99,0]]]
front=union([c(118)-c(88),net([[r0,B,r3],[r1,B,r2]]+wing,8)])
frame('Face',0,front,[(A,3.72),(S,3.72),(T,3.72),(B,7.24)],R,cutsX(-79))
mid=net([outline,[r0,L,M,r3],[r2,L,B,C,D,r1],[r2,M,B,r0],[B,r1],[B,r3],[A,L]]+wing,7.5)
frame('Middle',22,mid,[(p,3.72) for p in [A,S,T,C,D,L,M]]+[(B,7.24)],R,cutsX(-81))
inner=net([outline,[r0,E,D,r1],[r2,L,M,r3],[L,B,C,D],[r1,C,r3],[E,B,M],[r0,L],[B,D]],7.5)
frame('Return',38,inner,[(p,3.72) for p in [C,D,L,M]]+[(B,4.22),(E,4.22)],R)
def end(p,q):
 a,b,d,e=q
 return [[a,b,e,d,a],[a,p,e],[b,p,d]]
back=net([outline,[r0,E,D,r1],[r2,M,r3],[M,E],[D,r3],[r2,RN[0]],[r3,RN[1]],[r0,RG[0]],[r1,RG[1]],[M,N],[r0,F,r1],[F,G],[O,N,Q,P,N],[H,G,I,H],[r0,r2],[r1,r3]]+end(N,RN)+end(G,RG),7.5)
frame('Deck',55,back,[(p,3.72) for p in [D,M,N,O,P,Q,F,G,H,I]]+[(E,7.24)],R+RN+RG,[box(-200,-400,200,-113),box(-200,-113,200,99),box(-200,99,200,300)])
bridge=net([[r0,E,r1],[r2,E,r3],[r0,r2],[r1,r3]],7)
bridge=bridge-c(116.5,N)-c(116.5,G)
frame('Keystone',88,bridge,[(E,4.22)],R)
for j,p in enumerate(R+RN+RG):
 code='%02d'%(j+1)
 tube('tie'+code,p,0 if j<4 else 55,94 if j<4 else 90.4,3.5,role='tie')
 for k,(a,b) in enumerate(([(6,22),(28,38),(44,55),(61,88)] if j<4 else [(61,88)])):
  tube('post'+code+'abcd'[k],p,a,b,6.2,3.68,role='post',col='frame')
# Scales and readout hardware
def ring(r,w,n):
 s=c(r,res=240)-c(r-w,res=240)
 return s-union([rotate(box(-.32,r-(4 if i%10==0 else 2.7 if i%5==0 else 1.55),.32,r+1),i*360/n,origin=(0,0)) for i in range(n)])
for n in [354,355,365]:
 add('scale'+str(n),B,-1.6,1.6,ring(117,8,n),'dial','fix','gold','exchangeable marks',group='main' if n==354 else 'alternate',divisions=n)
add('Zodiac',B,-1.6,1.6,ring(108,14,360),'dial','fix','dark','equal degrees',divisions=360)
add('NodeDial',T,-1.6,1.6,ring(22,14,36),'dial','fix','blue','mount to Face1')
def hand(id,p,z,h,ax,length,rad,col,wide=3.0,hub=8,cut=None):
 s=union([c(hub),Polygon([(-wide,0),(-wide*.6,length-8),(-wide,length-8),(0,length),(wide,length-8),(wide*.6,length-8),(wide,0)])])-c(rad)
 if cut is not None:s=(s|c(6,[0,40]))-cut
 add(id,p,z,h,s,'hand',ax,col,'reference at +Y',2*rad,'bond')
hand('Sun',B,-5,3,'year',116,7.12,'gold',4.4,11)
hand('Moon',B,-18,3,'moon',108,4.12,'moon',5,9,c(2.75,[0,40]))
hand('Node',T,-6,3,'T',21,3.62,'red',2.5,6)
tube('Phase',U,-23,-19,15,2.62,'phase','bond','hand','phase')
spacer('PS1',U,-14.55,-13,2.5,'phase')
knob=c(11)-union([c(1.6,11.4*v(i*20)) for i in range(18)])-c(4.12)
# Turn from the front (-Z). Positive rotation appears clockwise. Cut the
# arrow into the outward end, then orient that end upward on the print bed.
arc=LineString([7*v(a) for a in range(-62,92,2)]).buffer(.76)
arrow=arc|Polygon([(0.55,4.95),(-3.8,6.25),(.55,9.1)])
assert knob.contains(arrow)
grip=ext(knob,16)-ext(arrow,1.12,-.24)
add('Input',B,-34,16,grip,'hand','moon','copper','Arrow faces out. Turn clockwise from front. Bond to Bcore only.',8.24,'bond',flip=True)
for ax,p in [('I',I),('Q',Q),('O',O)]:hand('hand'+ax,p,95.5,3,ax,13,3.62,'red',2.4,6)
for ax,p,turns,count,ds,bores in [('N',N,5,235,RN,[O,P,Q]),('G',G,4,223,RG,[F,H,I])]:
 t=np.linspace(0,turns*tau,turns*360+1)
 rad=81+31*t/t[-1]
 path=np.array([rad*np.sin(t),rad*np.cos(t)]).T
 groove=LineString(path).buffer(1.68,quad_segs=12)
 # plain back, shallow registration sockets for end ties
 s=c(116,res=140)-holes([(q-p,3.72) for q in [p,*bores]])
 body=ext(s,6)-ext(groove,3,3.6)
 for q in ds:body-=ext(c(3.68,q-p),3,-.4)
 # ticks cut at every cell boundary along the outboard side
 cuts=[]
 for j in range(count):
  ang=j*turns*360/count;r=81+31*j/count
  cuts.append(rotate(box(-.32,r+1.38,.32,r+(3.87 if j%5==0 else 2.86)),-ang,origin=(0,0)))
 body-=mf.Manifold.batch_boolean([ext(g,1,5.38) for g in cuts],mf.OpType.Add)
 add('Spiral'+ax,p,88,6,body,'dial','fix','dial','recessed track',turns=turns,divisions=count)
 arm=bar([0,0],[0,113],5.4)|c(8)
 add('Reader'+ax,p,101,4,arm-c(3.62)-bar([0,80],[0,113],1.95),'hand',ax,'gold','lift follower before reset',7.24,'bond')
 # removable headed slider: large top, cylindrical stem, small tracking tip
 body=ext(c(1.31),3.4)+ext(c(1.68),9.6,3.4)+ext(c(4.1),2.4,13)
 add('Cursor'+ax,p+[0,81],92.2,15.4,body,'slider','cursor'+ax,'red','lift-out, gravity seated',flip=True)
# Test plate, separate from instrument
test=box(-46,-17,46,17)-holes([([x,8],r) for x,r in zip([-37,-22,-6,12,32],[3.62,3.72,4.22,7.12,7.24])])-bar([-37,-8],[-16,-8],1.94)-bar([0,-8],[32,-8],1.68)
add('gauge',B,0,6,test,'coupon',group='test')
for j,r in enumerate([1.31,1.65,3.5,4,7]):tube('test'+str(j),B,0,12,r,group='test',role='coupon')
for i in ('e1','b3'):
 add('test'+i,B,0,4,wheels[i],'coupon',group='test')
add('testBed',B,0,5,bar([0,0],[0,40],9)-c(4.12)-c(4.12,[0,40]),'coupon',group='test')
tube('testPeg',B,0,12,4,group='test',role='coupon')
# Actual parts, print poses, and machine-readable assembly
main=[id for id,a in parts.items() if a['group']=='main']
def pose(id):
 x=geo[id].copy()
 if parts[id]['flip']:x.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]))
 x.apply_translation(np.r_[-x.bounds.mean(0)[:2],-x.bounds[0,2]])
 return x
if __name__=='__main__':
 for id,a in parts.items():
  m=pose(id);folder='Variants' if a['group']=='alternate' else 'Parts'
  a['file']=folder+'/'+id+'.stl';m.export(a['file'])
  assert m.extents[:2].max()<241,(id,m.extents)
  a['xy']=[round(x,3) for x in m.extents[:2]]
  a['volume']=round(m.volume,3)
  assert tm.load(a['file']).is_volume,id
 data=dict(parts=parts,pairs=pairs,axes={k:list(x) for k,x in xyz.items()},ep=json.load(open('Evidence/EP.json')))
 json.dump(data,open('Assembly.json','w'),indent=2)
 with open('Parts.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=['id','group','axis','role','x','y','z','h','od','bore','teeth','module','fit','description','file','volume'],extrasaction='ignore');w.writeheader()
  for a in sorted(parts.values(),key=lambda a:(a['group'],a['z'],a['id'])):w.writerow({k:round(v,5) if isinstance(v,float) else v for k,v in a.items()})
 print(len(main),'instrument parts',len(pairs),'meshes',len(wheels),'gears')
