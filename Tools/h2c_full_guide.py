"""Print guide with generated bed maps, stack dimensions and full-size templates."""
from pathlib import Path
from math import *
import json,os,pickle,zipfile
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
os.chdir(Path(__file__).resolve().parents[1])
for k,v in [('body','Arial'),('bold','Arial Bold'),('serif','Georgia'),('mono','Courier New')]:
 fm.registerFont(TTFont(k,'/System/Library/Fonts/Supplemental/'+v+'.ttf'))
path=Path('output/pdf/H2C-100-Assembly.pdf');work=Path('tmp/full');c=Canvas(str(path),pagesize=(612,792))
c.setTitle("Jonathan Rothberg's 2026 Antikythera | H2C 100% assembly guide");c.setAuthor('Antikythera project')
P=json.load(open('Tools/H2C-full.json'));stats=json.load(open(work/'report.json'));sz=json.load(open(work/'sizes.json'));S=pickle.load(open(work/'foot.p','rb'))
src=json.load(open('Assembly.json'));D=src['parts'];axes=src['axes'];ids={k:f'{i+1:02}.{j+1:02}'for i,L in enumerate(P) for j,(k,*_) in enumerate(L)}
ink='#112F3A';green='#106B65';copper='#994621';gray='#49606C';pale='#E6F3EF';cream='#F6F4EC';white='#FFFFFF';gold='#E8BD7F';line='#BACEC9'
def text(x,y,s,font='body',size=11,col=ink,align='left'):
 c.setFillColor(HexColor(col));c.setFont(font,size)
 {'left':c.drawString,'mid':c.drawCentredString,'right':c.drawRightString}[align](x,y,str(s))
def rect(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,y,w,h,stroke=0,fill=1)
def rule(x,y,u,v,col=line,w=.6):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x,y,u,v)
def circ(x,y,r,col=ink,w=.65,fill=None):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w)
 if fill:c.setFillColor(HexColor(fill))
 c.circle(x,y,r,fill=int(bool(fill)),stroke=1)
def shape(k,x,y,f,deg=0,fill='#B7D8D3',edge=green,lw=.28):
 c.saveState();c.translate(x,y);c.rotate(deg);c.scale(f,f)
 p=c.beginPath()
 for r in [S[k].exterior,*S[k].interiors]:
  for i,xy in enumerate(r.coords):(p.moveTo if not i else p.lineTo)(*xy)
  p.close()
 c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(edge));c.setLineWidth(lw/f);c.drawPath(p,stroke=1,fill=1,fillMode=0);c.restoreState()
num=0;y=780
def page(section,title):
 global num,y
 if num:
  if y<35:print('overflow',num,y)
  c.showPage()
 num+=1;c.bookmarkPage('p%d'%num);c.addOutlineEntry(title,'p%d'%num,level=0)
 rect(0,785,612,7,green)
 text(34,758,"JONATHAN ROTHBERG’S 2026 ANTIKYTHERA",'bold',9,green)
 text(578,758,'H2C    /    '+section.upper(),'bold',9,copper,'right');rule(34,746,578,746)
 text(34,711,title,'serif',25);assert fm.stringWidth(title,'serif',25)<547,title
 rule(34,37,578,37);text(34,21,'229T     /     SINGLE NOZZLE     /     100% EDITION     /     MM','bold',8,gray)
 text(578,20,'%02d'%num,'bold',10,green,'right');y=682
def para(t,size=11.25,col=ink):
 global y
 for l in simpleSplit(t,'body',size,543):
  text(34,y,l,'body',size,col);y-=size*1.33
 y-=7.5
def heading(t):
 global y
 y-=4;text(34,y,t,'bold',13,green);y-=20
def table(rows,widths,fs=10.2,h=20):
 global y
 assert sum(widths)<=546
 for j,row in enumerate(rows):
  rect(34,y+11-h,sum(widths),h,ink if not j else pale if j%2 else cream)
  x=34
  for v,w in zip(row,widths,strict=True):
   font='bold' if not j else 'body';s=min(fs,fs*(w-10)/max(.1,fm.stringWidth(str(v),font,fs)))
   if s<7.5:print(num,'small',v,s)
   text(x+5,y+11-h/2-s*.33,v,font,s,white if not j else ink)
   x+=w
  y-=h
 y-=11
def stamp(x,y,s,r=8):
 circ(x,y,r,white,.8,ink);text(x,y-2.65,s,'bold',8.1,white,'mid')
def clock(sec):
 m=round(sec/60);return f'{m//60} h {m%60:02d} min'


titles=[t['file'][3:-4].replace('_',' ') for t in stats]
notes=['Use the eight test pieces first. Keep e1 and b3 for the working mechanism.',
'Remove the brims. Roll each long shaft on a flat surface and reject bowed parts.',
'Keep the shims in order. Input is the ridged control knob. The cursors lift out.',
'Join the two parts of Face on the front frame pattern. Keep both readers straight.',
'Middle1 mates with Middle2 from print 03. Deck2 connects the two end sections.',
'Deck3 is the upper section. The Keystone bridge sits between the two rear dials.',
'The main wheel b1 has four spokes and 229 teeth. Support the rim during removal.',
'The eight-spoke e3 wheel rotates with e4 from print 09.',
'Lift the thin scale354 ring separately. Keep the offset hole on e4 clear.',
'The Metonic spiral sits above the carrier. Its groove faces outward.',
'Lift the two concentric pieces separately. The d2 gear sits inside the zodiac ring.',
'The lower Saros spiral has four turns. Protect its edges while lifting the disc.']
page('100%   /   Start here','Full-size Antikythera for the H2C')
c.drawImage('Social/front-2026.jpg',34,517,310,162.75);rect(344,517,234,162.75,ink)
for j,(a,b) in enumerate([('168 parts','41 gears plus eight extra fit pieces'),(f"{sum(t['g'] for t in stats):,.0f} g PLA",'Have two 1 kg spools available'),(clock(sum(t['sec'] for t in stats)),'Estimated printing time')]):
 text(361,648-48*j,a,'serif',18,gold);text(361,633-48*j,b,'body',9.8,white)
y=495
para('Open files 01–12 one at a time as H2C projects. Keep the saved positions and 100% scale. Use the 0.4 mm standard nozzle with one PLA filament. The open frame measures about 310 × 564 mm. The wooden enclosure is a viewer option.',11)
table([['File','Print','Objects','PLA','Estimate','Map']]+[[f'{i+1:02}',titles[i],str(t['n']),f"{t['g']:.1f} g",clock(t['sec']),str(i+3)]for i,t in enumerate(stats)],[43,184,54,74,126,63],10.4,18)
heading('Build in stages')
para('Check the fits on page 2 before continuing. Label every piece on the bed using the maps on pages 3–14. Assemble using pages 15–19. The shaft tables on pages 20–23 and gear pairs on pages 24–25 use plate.item numbers. For example, 03.46 is the knob.',10.8)
para('The last seven pages are full-size A3 patterns. Print those sheets at Actual Size and measure the 100 mm line. Never mix parts with the 75% kit. The assembly still needs a physical trial.',10.5,gray)
text(34,52,'Explore the model in Assembly view  >','bold',10,green);c.linkURL('https://jmrothberg.github.io/Antikythera/Antikythera.html',(34,44,342,66))
page('Print 01 first','Test the fit before committing a spool')
heading('Check the profile every time')
para('Use the H2C with a 0.4 mm standard nozzle, dry Generic PLA and a clean Textured PEI plate. The saved projects use Arachne walls, four wall loops, 22% infill, 0.12 mm elephant-foot compensation and no supports. Match the bed type to your actual plate. The display colors are suggestions. One material works throughout.')
para('The layer height is 0.16 mm except on 03, which uses 0.10 mm for thin washers. Five test pegs on 01 get 2 mm brims. Plate 02 uses a 3.5 mm outer brim. Check Preview before sending each job, especially the narrow Kpin and tall ties. Let the bed cool before lifting the parts. Use a thin spatula to support the large rings.')
heading('Use the eight test pieces on plate 01')
shape('gauge',147,480,2.12)
for j,x in enumerate([-37,-22,-6,12,32]):text(147+x*2.12,493,str(j+1),'bold',8.5,ink,'mid')
for j in range(5):
 x=312+53*j;shape('test'+str(j),x,482,2.12);text(x,456,'test'+str(j),'bold',9.4,green,'mid')
y=421
para('Orient the gauge with both slots at the bottom. The holes run left to right. Scrape off any first-layer lip before testing. The listed sizes are nominal diameters or slot widths.',10.7)
table([['Test hole','Peg','Expected fit'],['7.24','7.00','Bonding fit for ordinary gear bores.'],['7.44','7.00','Journal turns freely in the frame.'],['8.44','8.00','B and E inner shaft bearing.'],['14.24','14.00','Attachment to the annual or mean Moon tube.'],['14.48','14.00','Outer tube bearing.'],['3.88 slot','3.30','The K pin slides without binding.'],['3.36 slot','2.62','Check the tip of the spiral follower.']],[106,85,353],10,18)
heading('Try a pair of gears')
para('Set test3 and testPeg in testBed, 40 mm apart. Slip e1 and b3 onto the pegs. Rotate them together for several turns, then set both wheels aside for assembly. If they bind, clear strings and first-layer ridges. Check calibration and repeat the affected test parts before continuing. Never shrink a single wheel to make a pair fit.',11)
para('You will need calipers, a flat board, two support blocks, a square, labels, a fine file, tape, small clamps and a compatible gap-filling adhesive with a fine applicator.',10.4,gray)
heading('Before sending a print')
para('These are editable projects. Slice locally in the current Bambu Studio and check Preview. The command-line checker flagged three tool codes in Bambu’s own H2C startup and shutdown profiles, also on a stock test. All twelve jobs sliced successfully. If Studio reports an unresolved printer or nozzle error, stop and check the selected machine and process.',10.1,gray)
for i,L in enumerate(P):
 page('Plate map   /   %02d'%(i+1),f'{i+1:02}    {titles[i]}')
 text(34,687,notes[i],'body',10.6)
 f=1.375;left=(612-330*f)/2;base=230
 rect(left,base,330*f,320*f,'#F2F6F4')
 for j in range(0,331,25):rule(left+j*f,base,left+j*f,base+320*f,'#D4DFDD',.32)
 for j in range(0,321,25):rule(left,base+j*f,left+330*f,base+j*f,'#D4DFDD',.32)
 for j,(k,x,v,a) in enumerate(L,1):
  role=D[k]['role'];warm=role in ('wheel','hand','slider','coupon')
  shape(k,left+x*f,base+v*f,f,a,'#ECC38C' if warm else '#9CCBC3',copper if warm else green,.32)
 for j,(k,x,v,a) in enumerate(L,1):
  if k=='scale354':v+=113
  if k=='Zodiac':v+=101
  if k=='Keystone':v-=8
  if k=='testPeg':v+=.5
  stamp(left+x*f,base+v*f,str(j),7.35 if i in [0,1,2] else 8.7)
 text(306,216,'FRONT EDGE OF BED    /    TOP VIEW    /    BRIMS OMITTED','bold',8.2,green,'mid')
 count=ceil(len(L)/4);row=min(20,155/count);fs=9.4 if count>10 else 10.6
 for j,(k,*_) in enumerate(L):
  X=36+(j//count)*137;Y=193-row*(j%count);text(X,Y,'%02d'%(j+1),'bold',fs,copper);text(X+23,Y,k,'body',fs)
 if count<9:
  rule(34,85,578,85)
  text(34,65,stats[i]['file']+'     /     '+str(len(L))+' objects     /     '+clock(stats[i]['sec']),'bold',10,green)
parts=D
grey=gray
page('Assembly   /   1','Lay out the bearing plates')
para('Print files 01–12. Refer to the plate maps before lifting parts. Use masking tape to label each part. Sort the shims from 03 by height and bore. The A3 frame patterns are the final four sheets.')
heading('Datum and registration')
para('Set Face1 and Face2 front-down on a flat support with a central opening for Bcore. The front surface is Z = 0. Z increases towards the rear. Positive Y points to the upper spiral and X points right as viewed from the rear. Align split plate edges on the full-size drawings. Dry fit the rods through adjoining levels as a second alignment check before bonding the seams.')
table([['Level','Z range','Install and register'],['Face1 + Face2','0–6','Join at X = −79. Left wing carries A, S and T.'],['Middle1 + Middle2','22–28','Join at X = −81. Keep A, S, T and B coaxial.'],['Return','38–44','One plate. Smaller central bearing takes Bcore.'],['Deck1 + Deck2 + Deck3','55–61','Join at Y = −113 and 99. Check against all ties.'],['Keystone','88–94','Central bridge carries Ecore.'],['SpiralN / SpiralG','88–94','Grooves out. Blind sockets take short ties.']],[147,78,321])
heading('Permanent ties and removable plates')
para('The four 94 mm through-ties start flush at Face. Fit the matching a, b, c and d sleeve between successive plates. Their lengths are 16, 10, 11 and 27. Each of the eight shorter ties starts flush at the front of Deck and ends 2.4 mm inside a spiral. Each gets one 27 mm sleeve marked a.')
table([['Tie','Centre X, Y','Tie','Centre X, Y']]+[[f'{j:02}',f"{parts['tie%02d'%j]['x']:.2f}, {parts['tie%02d'%j]['y']:.2f}",f'{j+6:02}',f"{parts['tie%02d'%(j+6)]['x']:.2f}, {parts['tie%02d'%(j+6)]['y']:.2f}"] for j in range(1,7)],[75,198,75,198],10,17)
para('Only ties and posts are stationary. Do not bond the rotating rods into a frame. Temporarily clamp the stack and leave the rear plates removable until every stage turns.',10.8)
page('2   |   Z = 0–44','Install the input and the two branches')
heading('1   /   Side train and annual sleeve')
para('Seat rodA, rodS and rodT in Face1. Leave 6 mm of rodT projecting below the front surface for the node pointer. Slide Bpipe through the central bearing to Z = −13. Bond b1 to Bpipe at Z = 7. Mesh a1 and secure it to rodA. Its back is followed by shimA1 and r1. Place shimS1 and s1 on S so r1 and s1 meet at Z = 12. Add shimS2, s2, shimT1 and t1 for the Z = 17 pair.')
para('Fit BS1 above b1 and shimA2 above r1. Place the four a posts and lower Middle onto the ties. Check all four wheels and their mates under a slow turn of Bpipe. Hold mating flanks near the middle of their free play while adhesive sets. Do not bond Bcore to Bpipe.')
heading('2   /   Separate the two outputs of b2')
para('Install rods C, L, D and M from the rear of Middle. Fit b2 onto the back end of Bpipe. Mesh c1 to its right and l1 above left. Slide shimC1 and shimL1 into place. Install c2 and l2 above their respective first wheels. Set d1 and m1 into mesh, using shimM1 under m1. Bond gear bores only. C and L end inside Return. D and M pass through.')
table([['Z start','Left / calendar','Centre and right / Moon'],['7','a1 meshes b1','b1 attached to annual tube'],['12','r1 meshes s1','BS1 surrounds Bpipe'],['17','s2 meshes t1','Check axial play below Middle'],['29','l1 meshes b2','b2 also meshes c1'],['33.5','l2 meshes m1','c2 meshes d1']],[77,225,244])
heading('3   /   Prepare the return shafts')
para('Insert Bcore through Bpipe, leaving 34 mm at the front datum. Fit BS3 at Z = 33.5 on Bcore. Add the four b posts and Return. Seat the front of Ecore just inside Return at Z = 38.4. Check independent rotation of the inner B shaft and its sleeve. Each gear is 4 mm thick. Set depths with the stack list, not by clamping away the designed end float.')
page('3   |   Z = 45–71','Close the lunar return and carrier')
heading('4   /   Two concentric shafts at E')
para('Mesh e1 on Ecore with b3 on Bcore at Z = 45. Secure both to the inner shafts. The end of Bcore is flush with b3. Slide Epipe over Ecore, starting at Z = 50. Fit e2 to Epipe and mesh it with d2 on D after shimD1. Fit ES3 on the outer tube above e2. The central shafts must still turn independently of both outer tubes.')
heading('5   /   Fit the rear bearing deck')
para('Place the four c posts. Feed M, D and Epipe through Deck2 as the deck comes down. D ends inside the deck. Install ties 05–12 and rods F, G, H, I, N, O, P and Q in the indicated holes. The two output shafts G and N protrude to Z = 105. Place each rod’s first shim from the stack list before its first wheel.')
heading('6   /   Build the rotating platform on the bench')
para('Lay e3 flat, then centre ES1 between e3 and e4. Align spokes. Press Kstep through e4 from the rear with the large diameter seated flush at the front face of e4. The small upper journal must point radially outward, away from E. The two journal centres differ by 2.0625 mm. Bond the step to e4. Bond the two wheel faces to ES1 only. The entire platform must run freely around Epipe.')
para('Seat the platform on Epipe at Z = 62 and mesh m3 on M with e3. Use shimM2 beneath m3. Fit shimM3 and m2 above m3. At Z = 67, m2 must mesh with n1 and e4 with f1. Turn the annual tube slowly before fitting the lunar pin wheels. The carrier should turn backwards about 0.11258 turns per year viewed from the rear.')
heading('Checkpoint')
para('The carrier is a single rotating unit. Epipe, Ecore and the carrier have three separate angular velocities. A misplaced drop of adhesive across any two stops the train. Check the side of every wheel for rubbing and use a removable fixture to maintain the intended height.')
page('4   |   Z = 72–94','Set the eccentric and rear gearing')

heading('7   /   Pin and slot')
para('Bond Kpin into k1, flush on the front, projecting 5.5 mm towards the rear. Fit k1 freely over the large step and mesh it with e5. Fix e5 to Epipe. For the reference pose point the step offset, pin and slot to the right along +X from E. Slide k2 over the smaller journal and over the pin. Keep k2 free. Engage e6 and bond it only to Ecore. Fit Kcap on the journal tip with its bottom at Z = 81.65. Leave k2 free to turn.')
para('Check that the pin slides along the full slot without riding out. The pin centre moves from 15.94 to 20.06 mm from the k2 centre. These are running surfaces. The step and cap stay fixed to the platform.')
heading('8   /   Rear outputs')
table([['Z','Upper spiral N','Lower spiral G'],['72','n3 on N drives o1 on O','f2 on F drives g1 on G'],['77','n2 on N drives p1 on P','g2 on G drives h1 on H'],['82','p2 on P drives q1 on Q','h2 on H drives i1 on I']],[52,247,247])
para('Fit remaining shims and ES2. Slip the d posts and eight short-tie posts over their ties. Fit Keystone over Ecore, then SpiralN over N, O, P and Q and SpiralG over G, F, H and I. Register the eight blind sockets with the tie ends. Secure the stationary stack only after a smooth dry run. Maintain access for service.')
page('5   |   Readouts','Complete the instrument and test it')
heading('9   /   Register the scales')
para('Apply the full-size dial artwork on the first three A3 sheets or transfer the marks with a paint pen. Leave the grooves and every shaft hole clear. On the rear, fit handO, handQ and handI at Z = 95.5. Add shimN5 and shimG4, then the two slotted readers at Z = 101. At zero all five point up. The red sliders rest in the innermost ends of the grooves. Install them last with the rear facing up.')
heading('10   /   Front and phase differential')
para('Turn the frame over without the sliders. Attach Zodiac, NodeDial and one outer ring to the front, centred on their respective shafts. Use removable adhesive on the exchangeable ring. Its zero is at the top. Bond Node to T, then Sun, BS2 and phaseSun to the annual tube in increasing distance from Face. The Moon pointer goes on Bcore with its second bore 40 mm above B at zero.')
para('Slip phaseRod through Moon. The order from the viewer towards the mechanism is Phase, Moon, PS1, phaseMoon. Phase and phaseMoon are fixed to phaseRod. The rod turns inside the Moon pointer. Mesh phaseMoon with phaseSun before bonding Moon to Bcore and fitting Input. Use the arm’s outward direction as the phase index. Mark NEW there, FULL opposite and FIRST a quarter turn to the left on the face. This is an elongation dial.')
heading('11   /   Commission under hand power')
para('There is no spring. With the engraved arrow facing out, bond Input to Bcore only. Turn clockwise from the front. Find Input at 03.46. The engraved face sits flush with the 8 mm shaft end at Z = −34. Stop at the first sign of resistance and isolate the binding layer. The annual hand turns once and the node hand makes about 13.42 turns in a model year. With the rear up, support the frame on blocks clear of both hands and the control. Never rest it on the pointers.')
para('Lower each slider through the arm into the groove at the current radius. Lift and return it to the inner end before each track runs out. Remove sliders for transport, inversion and reverse travel near zero. Record play on reversal. Compare the first Saros after 223 model months and the Metonic return after 235. Physical performance is unverified.')
def fmt(x):return ('%.3f'%x).rstrip('0').rstrip('.')
for nm,groups in [('Drive, Moon arm and side branch',['year','moon','phase','A','S','T']),('Lunar return and carrier',['C','D','L','M','mean','return','carrier','K','J']),('Upper branch and Metonic dial',['N','O','P','Q','cursorN']),('Lower branch and Saros dial',['F','G','H','I','cursorG'])]:
 page('Shaft register',nm)
 para('Read each group from the front toward the rear. Z is measured from the outer surface of Face. Positions and part lengths are CAD targets in mm. Measure thin spacers after printing and check for free rotation before bonding. OD means outside diameter.',10.8)
 rows=[['Map ID','Part','Shaft','Z start','Z end','Length','OD / bore','Connection']]
 for a in groups:
  for k in sorted((k for k in sz if D[k]['axis']==a and D[k]['group']=='main'),key=lambda k:sz[k]['z']):
   q=sz[k];desc={'slider':'Lift out','spacer':'Slip on','arbor':'Rotating shaft','hand':'Fix to shaft','wheel':'Fix to shaft'}[D[k]['role']]
   desc={'k1':'Free on step','k2':'Free on step','ES1':'Join e3 and e4','e3':'Free on Epipe','e4':'Free on Epipe','Kstep':'Fix in e4','Kpin':'Fix in k1','Kcap':'Fix on step tip','Epipe':'Free on core','Bpipe':'Free on core','phaseRod':'Free in arm','Input':'Fix to Bcore'}.get(k,desc)
   dims=' / '.join(fmt(q[n]) if q[n] else '-' for n in ['od','bore'])
   axis={'year':'Bpipe','moon':'Bcore','phase':'phaseRod','carrier':'Carrier','mean':'Epipe','return':'Ecore','cursorN':'N','cursorG':'G'}.get(a,a)
   rows.append([ids[k],k,axis,fmt(q['z']),fmt(q['z']+q['h']),fmt(q['h']),dims,desc])
 table(rows,[46,66,61,51,52,48,96,124],9.5,min(20.0,490/len(rows)))
 para('A dash indicates no specified shaft diameter or central bore. Bond spacers only to their own moving group if needed. Keep adhesive away from every rotating bearing.',10.3,gray)
mapped=set()
for group,ls in enumerate([['phaseMoon phaseSun','a1 b1','r1 s1','s2 t1','l1 b2 c1','l2 m1','c2 d1','b3 e1','d2 e2','e3 m3'],['m2 n1','e4 f1','e5 k1','n3 o1','f2 g1','e6 k2','n2 p1','g2 h1','p2 q1','h2 i1']]):
 page('Gear pairs   /   %d of 2'%(group+1),['Front gearing and lunar return','Rear gearing and pin wheels'][group])
 para('Viewed from the rear, in increasing Z order. Each drawing is enlarged separately. Read the plate and map ID beside each wheel. T gives the tooth count. Check every pair before securing the hubs.',10.5)
 for j,combo in enumerate(ls):
  X=34+j%2*276;Y=643-117*(j//2)
  keys=combo.split();points=[]
  for k in keys:
   z=sz[k];points.append((k,z['x']+z['center'][0],z['y']+z['center'][1]))
  for u,v in src['pairs']:
   if u in keys and v in keys:mapped.add((u,v))
  l,b=[min(S[k].bounds[w]+(x,v)[w] for k,x,v in points)for w in (0,1)]
  r,t=[max(S[k].bounds[w+2]+(x,v)[w] for k,x,v in points)for w in (0,1)]
  fac=min(138/(r-l),91/(t-b))
  rect(X,Y-107,268,107,'#F0F6F4')
  text(X+154,Y-18,'Z  '+fmt(z['z'])+' mm','bold',10,green)
  for ix,(k,u,v) in enumerate(points):
   x=X+75+(u-(l+r)/2)*fac;h=Y-53+(v-(t+b)/2)*fac
   shape(k,x,h,fac,fill='#B5DAD4' if ix%2==0 else '#EAC491',edge=green if ix%2==0 else copper,lw=.35)
   tag={'phaseMoon':'Moon','phaseSun':'Sun'}.get(k,k);w=fm.stringWidth(tag,'bold',8)+3
   rect(x-w/2,h-5,w,10,ink);text(x,h-2.7,tag,'bold',8,white,'mid')
   yy=Y-37-19*ix;text(X+154,yy,ids[k],'bold',8.6,copper);text(X+182,yy,k,'bold',8.6);text(X+261,yy,str(D[k]['teeth'])+'T','body',8.6,ink,'right')
 text(34,50,'Diagrams show the reference position. For the eccentric, use the pin and slot alignment on page 18.','body',9.5,gray)
assert len(mapped)==len(src['pairs'])==21

def pattern(section,title):
 global num,y
 c.showPage();num+=1;c.setPageSize((297*mm,420*mm))
 c.bookmarkPage('p%d'%num);c.addOutlineEntry(title,'p%d'%num)
 text(34,1135,"JONATHAN ROTHBERG’S 2026 ANTIKYTHERA     /     H2C   100%",'bold',11,green)
 text(800,1135,section.upper()+'     /     '+str(num),'bold',11,copper,'right')
 rule(34,1117,800,1117);text(34,1070,title,'serif',27);y=1039
def ruler():
 text(34,64,'A3   /   ACTUAL SIZE   /   VERIFY 100 mm','bold',8.4,green)
 rule(34,51,34+100*mm,51,ink,.75)
 for j in range(11):rule(34+j*10*mm,47,34+j*10*mm,55 if j in [0,10] else 52.5,ink,.65)
def decktemplate(title,keys,ax,ties,dx,dy,angle,note):
 pattern('1:1 join pattern',title);para(note,10.5);ruler()
 c.saveState()
 clip=c.beginPath();clip.rect(36,126,770,808);c.clipPath(clip,stroke=0)
 c.translate(421,530);c.rotate(angle);c.scale(mm,mm);c.translate(-dx,-dy)
 for j,k in enumerate(keys):
  u,v=sz[k]['center'];shape(k,u,v,1,fill='#EFF6F4' if j==0 else '#FCF4E6',edge=green if j==0 else copper,lw=.19)
 for a in list(ax)+list(ties):
  if isinstance(a,int):q=sz['tie%02d'%a];u,v=q['x'],q['y']
  else:u,v=[t for t in axes[a]]
  if abs(v-dy)>139:continue
  c.saveState();c.translate(u,v);c.rotate(-angle)
  text(0,-.88,('%02d'%a) if type(a)==int else a,'bold',2.52,copper if type(a)==int else ink,'mid')
  c.restoreState()
 c.restoreState()
def radial(a,r,t,size=2.5,col=ink):
 c.saveState();c.rotate(-a);text(0,r-size*.32,t,'bold',size,col,'mid');c.restoreState()
def dialframe(title,note):
 pattern('1:1 dial transfer',title);para(note,10.5);ruler()
 c.saveState();c.translate(421,530);c.scale(mm,mm)
def ring(r):circ(0,0,r,gray,.23)
for a,turns,n in [('N',5,235),('G',4,223)]:
 name='Metonic' if a=='N' else 'Saros'
 dialframe(name+'   /   Spiral'+a,'Align the holes and the inner track start at the top. Transfer the marks with a fine pen. Leave both edges of the groove and all bearing holes clear.'+(' S and L flag eclipse possibilities. Lowercase marks are restored. A question mark denotes uncertainty.' if a=='G' else ''))
 ring(116);ring(78)
 for off in (-1.68,1.68):
  p=c.beginPath()
  for j in range(turns*360+1):
   r=81+31*j/(turns*360)+off;t=radians(j);(p.lineTo if j else p.moveTo)(r*sin(t),r*cos(t))
  c.setLineWidth(.12);c.setStrokeColor(HexColor(gray));c.drawPath(p,stroke=1,fill=0)
 for j in range(n):
  t=360*j*turns/n;r=81+31*j/n;mark=src['ep'].get(str(j+1),'')if a=='G' else ''
  c.saveState();c.rotate(-t);rule(0,r-4.15,0,r-1.9,green,.15);c.restoreState()
  radial(t+180*turns/n,r-3.06,str(j+1)+(' '+mark if mark else ''),1.95,copper if mark else ink)
 for ax in ('NOPQ' if a=='N' else 'GFHI'):
  x,v=[one-two for one,two in zip(axes[ax],axes[a])];circ(x,v,3.72,ink,.22)
  if ax in 'OQI':
   c.saveState();c.translate(x,v);ring(14);nsmall=3 if ax=='I' else 4
   for j in range(nsmall):
    direction=(-1 if ax=='O' else 1)*360/nsmall
    radial((j+.5)*direction,10,['0','+8','+16'][j] if ax=='I' else str(j+1),2.8)
    c.saveState();c.rotate(-j*direction);rule(0,5,0,14,ink,.2);c.restoreState()
   text(0,-19,{'O':'GAMES','Q':'CALLIPPIC','I':'EXELIGMOS'}[ax],'bold',3.3,green,'mid');c.restoreState()
 text(0,49 if a=='N' else 33,name.upper(),'serif',7.8,green,'mid');text(0,42 if a=='N' else 26,f'{turns} TURNS    /    {n} MONTHS','bold',3.25,ink,'mid')
 text(0,-56,'LIFT AND RESET AT THE LAST CELL','bold',3.15,copper,'mid')
 c.restoreState()
dialframe('Zodiac, calendar, node and phase','View from the front. The outside ring has 354 divisions. Mark the two annuli separately. The node dial and phase disc shown in the middle mount separately on T and phaseRod. Keep all bearings clear.')
for r in [94,108,109,117]:ring(r)
for n,r in [(360,108),(354,117),(36,22)]:
 c.saveState()
 if n==36:c.translate(45,0);ring(22);ring(8)
 for j in range(n):
  c.saveState();c.rotate(-360*j/n);rule(0,r,0,r-(4 if j%10==0 else 2.65 if j%5==0 else 1.55),ink,.23);c.restoreState()
  if n==354 and j%10==0:radial(360*j/n,111.35,str(j),2.3)
  if n==36 and j%3==0:radial(360*j/n,14.1,str(10*j),2.25)
 c.restoreState()
for j,w in enumerate('ARIES TAURUS GEMINI CANCER LEO VIRGO LIBRA SCORPIO SAGITTARIUS CAPRICORN AQUARIUS PISCES'.split()):radial(j*30+15,99,w,4)
c.translate(-32,0);c.setFillColor(HexColor(ink));c.wedge(-15,-15,15,15,0,180,stroke=0,fill=1);ring(15);circ(0,0,2.62,copper,.23)
for j,w in enumerate(['NEW','FIRST','FULL','LAST']):radial(-90*j,10,w,2.45,white if j==0 else copper if j%2 else ink)
c.restoreState()
decktemplate('Face1 and Face2',['Face1','Face2'],'ASTB',range(1,5),-14,0,-90,'Rear view rotated clockwise. The top of the mechanism points to the right on this sheet. Fit the two flat cuts together. Letters mark rotating axes, numbers mark fixed ties.')
decktemplate('Middle1 and Middle2',['Middle1','Middle2'],'ASTBCLMD',range(1,5),-14,-1,-90,'Rear view rotated clockwise. The top points to the right on this sheet. The split differs slightly from Face. Check A, S, T and B with the frame dry-fitted.')
decktemplate('Lower joint of the deck',['Deck1','Deck2'],'FGHIDME',list(range(1,5))+list(range(9,13)),0,-141,0,'Rear view, top toward the page title. Align Deck1 below Deck2. The drawing shows the joint and crops the far ends. Use the next page for the other seam.')
decktemplate('Upper joint of the deck',['Deck2','Deck3'],'NOPQDME',list(range(1,9)),0,76,0,'Rear view, top toward the page title. Align Deck3 above Deck2. Check that both joints stay flat. Keep the numbered holes clear for the short and long ties.')
assert num==32
c.save()
with zipfile.ZipFile('Downloads/Antikythera-H2C-100.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(path,'H2C-100/00_Assembly_Guide.pdf')
 for t in stats:z.write(Path('H2C','100%',t['file']),'H2C-100/'+t['file'])
