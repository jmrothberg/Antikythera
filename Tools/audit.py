"""Independent numerical audit of the two published node trains and holding-centre trial."""
from fractions import Fraction as R
import csv,math,json,itertools,numpy as np
from pathlib import Path
out=Path('Validation')
def drift(b,s,u,t):return R(4237,235)*R(b*63*u,48*s*t)-242
with open(out/'node-audit.csv','w') as f:
 w=csv.writer(f);w.writerow('b1 s1 s2 t1 excess_turns_per_Saros phase_deg_per_Saros module_BA module_AS module_ST'.split())
 for b,s,u,t in [(229,57,56,22),(228,34,61,40)]:
  v=drift(b,s,u,t);w.writerow([b,s,u,t,str(v),float(v*360),277/(b+48),120/(63+s),78/(u+t)])
with open(out/'node-search.csv','w') as f:
 w=csv.writer(f);w.writerow('module_min module_max b1 candidates best_s1 best_s2 best_t1 signed_error_degrees within_one_degree'.split())
 for lo,hi in [(.9,1.1),(.75,1.25)]:
  pool=[]
  for s,u,t in itertools.product(range(15,81),repeat=3):
   m1=120/(63+s);m2=78/(u+t)
   if lo<=m1<=hi and lo<=m2<=hi and (s/2+.9)*m1<30 and (u/2+.9)*m2<30:pool.append((s,u,t))
  for b in range(216,232):
   rank=sorted([(abs(drift(b,*x)),x) for x in pool]);s,u,t=rank[0][1]
   w.writerow([lo,hi,b,len(pool),s,u,t,float(360*drift(b,s,u,t)),sum(x[0]<R(1,360) for x in rank)])
# Test radial follower and slot clearance in the manufactured profile, incl. arc discretisation.
from shapely.geometry import LineString,Point
with open(out/'follower.csv','w') as f:
 w=csv.writer(f);w.writerow(['turns','samples','max_chord_deviation_mm','minimum_radial_clearance_mm'])
 for n in [4,5]:
  u=np.linspace(0,2*np.pi*n,360*n+1);r=81+31*u/u[-1]
  path=np.array([r*np.sin(u),r*np.cos(u)]).T
  q=(u[1:]+u[:-1])/2;s=81+31*q/u[-1];a=np.array([s*np.sin(q),s*np.cos(q)]).T
  err=np.linalg.norm((path[1:]+path[:-1])/2-a,axis=1).max()
  w.writerow([n,len(q),err,1.68-1.31-err]);assert err<.01
# Gearing tooth tip width in each design. A useful preflight value for different nozzles.
with open(out/'tips.csv','w') as f:
 w=csv.writer(f);w.writerow(['design','gear','count','module','tip_chord_mm','pitch_thickness_mm'])
 for prefix in ['', 'Variant228/']:
  for a in json.load(open(prefix+'Assembly.json'))['parts'].values():
   if not a.get('teeth'):continue
   n=a['teeth'];m=a['module'];r=n*m/2;pa=math.radians(22.5);ra=r+.9*m
   u=math.acos(r*math.cos(pa)/ra);ang=math.pi/(2*n)-.16/(2*r)+math.tan(pa)-pa-math.tan(u)+u
   w.writerow([228 if prefix else 229,a['id'],n,m,2*ra*math.sin(ang),m*math.pi/2-.16])
