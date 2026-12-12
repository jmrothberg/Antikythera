"""Local angular frequency exploration. Pixel origin upper left. No count prior within search band."""
import zipfile,io,csv
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
z=zipfile.ZipFile('tmp/tiff.zip')
def load(n):
 a=Image.open(io.BytesIO(z.read(next(f for f in z.namelist() if f.endswith('-%03d.tif'%n)))))
 a.save('Evidence/tiff%d.png'%n)
 return np.asarray(a.convert('L'),float)
def spectrum(a,x,y,lo,hi,ri,ro,n0,n1):
 t=np.deg2rad(np.linspace(lo,hi,720,endpoint=False));r=np.arange(ri,ro)[:,None]
 p=ndi.map_coordinates(a,[y+r*np.sin(t),x+r*np.cos(t)],order=1)
 p=p-ndi.gaussian_filter1d(p,13,axis=1,mode='wrap' if hi-lo==360 else 'nearest')
 if hi-lo!=360:p*=np.hanning(720)
 n=np.arange(n0,n1+1)
 # frequency grid in whole teeth
 power=np.sum(np.abs(np.fft.rfft(p,n=720*int(360/(hi-lo)),axis=1)[:,n])**2,axis=0)
 return n,power
with open('Evidence/periods.csv','w') as f:
 w=csv.writer(f);w.writerow(['slice','x_px','y_px','N_peak','power','runner_up','power_ratio'])
 for ns,x0,y0,args in [([378,381,382,384],1355,985,(0,360,78,103,20,60)),([421,425,429,433],1393,1236,(90,270,115,148,30,70))]:
  for n in ns:
   a=load(n);rows=[]
   for x in range(x0-6,x0+7):
    for y in range(y0-6,y0+7):
     freq,p=spectrum(a,x,y,*args);i,j=np.argsort(-p)[:2]
     row=[n,x,y,freq[i],round(p[i]),freq[j],round(p[i]/p[j],3)]
     w.writerow(row);rows.append(row)
   print(max(rows,key=lambda k:k[4]),rows[84])
