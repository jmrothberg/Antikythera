import math as m,numpy as np
from fractions import Fraction as R
from math import tau
from pathlib import Path
other=Path(__file__).resolve().parent.parent.name=='Variant228'
bb,ss,uu,tt=(228,34,61,40) if other else (229,57,56,22)
def solve(t):
 # radians in rear coordinates
 y=tau*t
 w=dict(fix=0,year=y,A=-y*bb/48,C=-y*64/38,L=-y*64/38,mean=-y*254/19,carrier=-y*477/4237,N=-y*5/19)
 w.update(S=-w['A']*63/ss,D=-w['C']*2,M=-w['L']*53/96,F=-w['carrier']*188/53,O=y/4,P=y*5/76,Q=-y/76)
 w.update(T=-w['S']*uu/tt,G=-w['F']*30/54,K=2*w['carrier']-w['mean'])
 a=w['K']-w['carrier'];delta=m.atan2(2.0625*m.sin(a),18-2.0625*m.cos(a))
 w.update(J=w['K']+delta,H=-w['G']/3,I=w['G']/12,moon=-w['mean']+delta)
 w.update(phase=2*w['moon']-y)
 w['return']=-w['moon'];return w
def transform(a,w,t):
 x,y,z=a['x'],a['y'],a['z'];s=a['axis'];ang=w.get(s,0)
 def rot(u,phi):return u*complex(m.cos(phi),m.sin(phi))
 pos=complex(x,y)
 if s in ['K','J','carrier'] and x>0:
  pos=-40j+rot(50 if s!='J' else 52.0625,w['carrier'])
  if a['id']=='Kpin':pos+=rot(18,w['K'])
 elif s=='phase':pos=rot(40j,w['moon'])
 elif s.startswith('cursor'):
  k=s[-1];ang=w[k];pos-=81j
  pos+=rot(1j*(81+31*((-ang/tau/(5 if k=='N' else 4))%1)),ang)
 return pos.real,pos.imag,z,ang
if __name__=='__main__':
 import json
 d=json.load(open('Assembly.json'));parts=d['parts']
 assert R(64,38)*R(48,24)*R(127,32)==R(254,19)
 assert R(64,38)*R(53,96)*R(15,53)==R(5,19)
 assert R(64,38)*R(53,96)*R(27,223)==R(477,4237)
 assert R(477,4237)*R(188,53)*R(30,54)==R(940,4237)
 assert R(254,19)-R(477,4237)==R(239*235,4237)
 dt=R(bb,48)*R(63,ss)*R(uu,tt)-R(242*235,4237)
 print('Draconic mismatch per Saros, degrees',float(dt*R(4237,235)*360))
 err=0;mind=99;maxd=0;phase=0
 for t in np.linspace(0,76,12001):
  w=solve(t)
  ps={k:transform(a,w,t) for k,a in parts.items() if a['role']=='wheel' or k=='Kpin'}
  for i,j in d['pairs']:
   u,v=parts[i],parts[j];n,l=u['teeth'],v['teeth']
   x,y,_,a=ps[i];X,Y,_,b=ps[j];m1=m.atan2(Y-y,X-x)
   err=max(err,abs(m.hypot(X-x,Y-y)-(n+l)*u['module']/2))
   phase=max(phase,abs(m.remainder((m1-a-u['clock'])*n+(m1+m.pi-b-v['clock'])*l-m.pi,tau)))
  x,y=ps['Kpin'][:2];X,Y,_,b=ps['k2']
  rel=complex(x-X,y-Y)*m.e**(-1j*b)
  err=max(err,abs(rel.imag));mind=min(mind,rel.real);maxd=max(maxd,rel.real)
 print('max geometric error',err,'max phase residual',phase,'slot range',mind,maxd)
 assert err<1e-7 and phase<1e-7 and mind>15.45 and maxd<20.55
 print('PASS')
