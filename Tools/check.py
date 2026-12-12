from build import *
def overlap(a,b):
 x=a.bounding_box();y=b.bounding_box()
 return all(min(x[j+3],y[j+3])-max(x[j],y[j])>.0001 for j in range(3))
issues=[]
for i,j in combinations(main,2):
 a,b=solids[i],solids[j]
 if overlap(a,b):
  q=(a^b).volume()
  if q>.00005:issues.append([i,j,q]);print('CLASH',i,j,q,flush=True)
print('initial',len(issues))
with open('Validation/mesh.csv','w') as f:
 print('driver,mate,contact_ratio,min_gap_mm,intersection_mm2',file=f)
 for i,j in pairs:
  a,b=parts[i],parts[j]
  n,l=a['teeth'],b['teeth'];m=a['module'];pa=radians(22.5)
  cr=sum(sqrt((r+.9*m)**2-(r*cos(pa))**2)-r*sin(pa) for r in [n*m/2,l*m/2])/(pi*m*cos(pa))
  lo=100;hi=0
  dx,dy=b['x']-a['x'],b['y']-a['y']
  for ang in np.arange(72)*360/72:
   x=rotate(wheels[i],ang/n,origin=(0,0));y=shift(rotate(wheels[j],-ang/l,origin=(0,0)),dx,dy)
   lo=min(lo,x.distance(y));hi=max(hi,x.intersection(y).area)
  print(i,j,round(cr,4),round(lo,5),round(hi,7),sep=',',file=f,flush=True)
  print(i,j,cr,lo,hi,flush=True)
  if hi>.00001 or cr<=1:issues.append([i,j,cr,hi])
assert not issues,issues
