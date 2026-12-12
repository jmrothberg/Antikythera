from PIL import Image,ImageDraw
import numpy as np,zipfile,io,json,hashlib
from scipy import ndimage as ndi
from scipy.optimize import minimize_scalar
from pathlib import Path
out=Path('Evidence')
meta=json.load(open(out/'raw.json'))['data']['latestVersion']['files']
for id,file in [(3227451,'tiff'),(3227541,'raw')]:
 d=next(f['dataFile'] for f in meta if f['dataFile']['id']==id)
 with open('tmp/'+file+'.zip','rb') as f:
  h=hashlib.file_digest(f,'md5').hexdigest()
 print(d['filename'],h,d['md5']);assert h==d['md5']
 z=zipfile.ZipFile('tmp/'+file+'.zip')
 for n in ([297,310,324,351,355,382,405] if file=='tiff' else [1,151,305]):
  f=next(s for s in z.namelist() if s.lower().endswith('%03d.tif'%n))
  a=Image.open(io.BytesIO(z.read(f)))
  if file=='raw':
   x=np.asarray(a).astype(float)
   a=Image.fromarray((255*np.clip(x/np.percentile(x,99),0,1)**.5).astype('uint8'))
  a.save(out/(file+str(n)+'.png'))
  a.thumbnail((640,640));a.save('tmp/%s.png'%n)
a=np.array(Image.open(out/'tiff310.png').convert('L'),float)
def sector(x,y,lo,hi):
 r=np.arange(590,700)[:,None]
 t=np.deg2rad(np.linspace(lo,hi,1000))
 p=ndi.map_coordinates(a,[y+r*np.sin(t),x+r*np.cos(t)],order=1)
 # remove relief and reconstruct angular period from summed power across radii
 p=(p-ndi.gaussian_filter1d(p,12,axis=1))*np.hanning(1000)
 freq=np.fft.rfftfreq(24000,(hi-lo)/999/360)
 w=(freq>=185)&(freq<265)
 powr=np.sum(abs(np.fft.rfft(p,24000,axis=1)[:,w])**2,axis=0)
 return freq[w][powr.argmax()],powr.max()
with open(out/'b1-spectrum.csv','w') as f:
 print('center_x,center_y,start_deg,end_deg,peak_teeth,power',file=f)
 for x in [1198,1207,1216]:
  for y in [875,884,893]:
   for lo,hi in [(-92,-34),(-88,-60),(-66,-36),(-82,-40),(-100,-25)]:
    peak,p=sector(x,y,lo,hi)
    print(x,y,lo,hi,round(peak,2),round(p),sep=',',file=f)
    if x==1207 and y==884:print(lo,hi,peak)
# least-squares rigid alignment of each measured section with a uniform circular template
h=np.genfromtxt(out/'holes.tab',delimiter='\t',skip_header=1)
def fit(ids,trim,N):
 num=den=norm=0;m=0
 for k in ids:
  v=h[h[:,0]==k]
  if trim:v=v[1:-1]
  if len(v)<2:continue
  w=np.exp(2j*np.pi*v[:,1]/N); w-=w.mean()
  z=v[:,3]+1j*v[:,4];z-=z.mean()
  num+=abs(np.vdot(w,z));den+=np.vdot(w,w).real;norm+=np.vdot(z,z).real;m+=len(w)
 return np.sqrt((norm-num*num/den)/m),num/den,m
with open(out/'hole-fit.csv','w') as f:
 print('sections,trim_each_end,N,rms_mm,radius_mm,hole_count',file=f)
 for ids in [[1,2,3,5,6,7],[1,2,3],[1,2],[2,3],[1,3],[3]]:
  for tr in [0,1]:
   opt=minimize_scalar(lambda n:fit(ids,tr,n)[0],bounds=(280,460),method='bounded')
   print(ids,tr,opt.x,fit(ids,tr,opt.x),fit(ids,tr,365)[0])
   for N in [opt.x,*range(340,371)]:
    print(''.join(map(str,ids)),tr,N,*fit(ids,tr,N),sep=',',file=f)
