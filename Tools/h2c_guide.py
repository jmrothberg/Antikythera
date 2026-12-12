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
path=Path('output/pdf/H2C-Assembly.pdf');work=Path('tmp/h2c');c=Canvas(str(path),pagesize=(612,792))
c.setTitle("Jonathan Rothberg's 2026 Antikythera | H2C assembly guide");c.setAuthor('Antikythera project')
P=json.load(open('Tools/H2C-layout.json'));stats=json.load(open(work/'report.json'));sz=json.load(open(work/'sizes.json'));S=pickle.load(open(work/'foot.p','rb'))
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
 rule(34,37,578,37);text(34,21,'229T     /     SINGLE NOZZLE     /     75% EDITION     /     MM','bold',8,gray)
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
 assert sum(widths)<=545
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
titles=['Fit and bridges','Deck and shafts','Front and readers','Metonic and main wheel','Carrier and calendar','Saros and zodiac']
notes=['Keep the eight test pieces separate. The two wheels e1 and b3 are working parts.','The top rows hold shafts. Ties begin at 25 and posts at 37. Remove the outer brims.','Bag shims by number. The smallest ones are only 0.4 mm high after slicing.','Lift the four wheels inside b1 separately. The large solid disc is the upper spiral.','Lift the fine 354-division outer ring separately from the eight-spoke e4 wheel.','The zodiac ring surrounds d2. The large solid disc is the lower spiral.']
page('Start here','Six prints for the Antikythera mechanism')
c.drawImage('Social/front-2026.jpg',34,492,350,183.75);rect(384,492,194,183.75,ink)
for j,(a,b) in enumerate([('168 parts','41 gears + frame and dials'),(f"{sum(t['g'] for t in stats):.0f} g PLA",'One full 1 kg spool'),(clock(sum(t['sec'] for t in stats)),'Estimated printing time')]):
 text(401,642-54*j,a,'serif',19,gold);text(401,625-54*j,b,'body',9.6,white)
y=469
para('Open each file as a project in Bambu Studio. Leave scale at 100%. The reduction is built into the parts. Keep the bed positions and print by layer. Check the filament mapping to one installed 0.4 mm standard nozzle before slicing.')
table([['File','Print','Parts','PLA','Estimate','Map']]+[[f'{i+1:02}',titles[i],str(t['n']),f"{t['g']:.1f} g",clock(t['sec']),str(i+3)]for i,t in enumerate(stats)],[43,184,54,74,126,63],10.5,19.5)
heading('Start with 01. Check the fit before printing 02.')
para('The count on 01 includes eight test pieces. Run the checks on page 2. Label every part on its plate using pages 3–8. Assemble with pages 9–13 and the shaft tables on pages 14–17. Print the paper patterns on pages 18–24 at Actual Size. See pages 25–26 for drawings of every gear pair.',11)
para('This open-frame prototype uses the 229-tooth wheel and 354-mark ring. The viewer’s wooden enclosure and covers are separate visual reconstructions. Use only this kit’s dimensions. Allow about 233 × 423 mm for the complete instrument. Physical operation still needs a bench test.',10.4,gray)
text(34,53,'Open the interactive model and choose Assembly or Exploded  ↗'.replace(' ↗','  >'),'bold',10.7,green);c.linkURL('https://jmrothberg.github.io/Antikythera/Antikythera.html#case',(34,48,420,68))
page('Print 01 first','Test the fit before committing a spool')
heading('Check the profile every time')
para('Use the H2C with a 0.4 mm standard nozzle, dry Generic PLA and a clean Textured PEI plate. The saved projects use Arachne walls, four wall loops, 22% infill, 0.12 mm elephant-foot compensation and no supports. Match the bed type to your actual plate. The display colors are suggestions. One material works throughout.')
para('The layer height is 0.15 mm except on 03, which uses 0.10 mm for thin washers. Five test pegs on 01 get 2 mm brims. Plate 02 uses a 3.5 mm outer brim. Check Preview before sending each job, especially the narrow Kpin and tall ties. Let the bed cool before lifting the parts. Use a thin spatula to support the large rings.')
heading('Use the eight test pieces on plate 01')
shape('gauge',147,480,2.85)
for j,x in enumerate([-37,-22,-6,12,32]):text(147+x*.75*2.85,493,str(j+1),'bold',8.5,ink,'mid')
for j in range(5):
 x=312+53*j;shape('test'+str(j),x,482,2.85);text(x,456,'test'+str(j),'bold',9.4,green,'mid')
y=421
para('Orient the gauge with both slots at the bottom. The holes run left to right. Scrape off any first-layer lip before testing. The listed sizes are nominal diameters or slot widths.',10.7)
table([['Gauge','Opening','Use this pin','Pass condition'],['1 / gear','5.49','test2  •  5.25','Slides on with room for adhesive'],['2 / journal','5.69','test2  •  5.25','Turns without sticking'],['3 / core','6.44','test3  •  6.00','Turns freely'],['4 / sleeve bond','10.74','test4  •  10.50','Slides on without forcing'],['5 / sleeve bearing','10.98','test4  •  10.50','Turns freely'],['Left slot','3.055','test1  •  2.475','Slides end to end'],['Right slot','2.52','test0  •  1.965','Slides end to end']],[117,77,125,225],10.2,18)
heading('Try a pair of gears')
para('Set test3 and testPeg in testBed, 30 mm apart. Slip e1 and b3 onto the pegs. Rotate them together for several turns, then set both wheels aside for assembly. If they bind, clear strings and first-layer ridges. Check calibration and repeat the affected test parts before continuing. Never shrink a single wheel to make a pair fit.',11)
para('You will need calipers, a flat board, two support blocks, a square, labels, a fine file, tape, small clamps and a compatible gap-filling adhesive with a fine applicator.',10.4,gray)
heading('Before sending a print')
para('These are editable projects. Slice locally in the current Bambu Studio and check Preview. The command-line checker flagged three tool codes in Bambu’s own H2C startup and shutdown profiles, also on a stock test. All six jobs sliced successfully. If Studio reports an unresolved printer or nozzle error, stop and check the selected machine and process.',10.1,gray)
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
  if k=='scale354':v+=84
  if k=='Zodiac':v+=75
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
def diagram(keys,labels,x,v,f,offset=(0,0)):
 for k in keys:
  u,w=sz[k]['center'];shape(k,x+f*(u+offset[0]),v+f*(w+offset[1]),f,fill='#D6EAE5')
 for a in labels:
  u,w=axes[a];stamp(x+f*(.75*u+offset[0]),v+f*(.75*w+offset[1]),a)
page('Assembly   /   1 of 5','Register the frame and stationary ties')
heading('Work from the rear, with the upper spiral away from you')
para('The front surface of Face is Z = 0. Positive Z goes up the stack toward the back. A negative number means the part projects out of the front. Use blocks under the frame with a clear gap for the projecting shaft. The small side train is on your left in this view.')
diagram(['Return'],'BCDLEM',169,511,1.13);diagram(['Keystone'],'E',448,511,1.13)
text(169,404,'RETURN   /   01.01','bold',9,green,'mid');text(448,404,'KEYSTONE   /   03.02','bold',9,green,'mid')
y=378
para('The first two digits of a kit ID give the plate. The last two give its map number. Use the actual-size patterns on pages 18–21 to dry-fit Face1 to Face2, Middle1 to Middle2 and Deck1 to Deck2 to Deck3. Align with the ties. Bond only the matching flat cut edges on a protected, flat board. Keep joints flush and clear the openings.',11)
table([['Stationary layer','Z range','Sleeves fitted just above it'],['Face','0 to 4.50','post01a–04a, length 12.00'],['Middle','16.50 to 21.00','post01b–04b, length 7.50'],['Return','28.50 to 33.00','post01c–04c, length 8.25'],['Deck','41.25 to 45.75','post01d–04d and post05a–12a, length 20.25'],['Keystone and spirals','66.00 to 70.50','No stationary sleeves above this level']],[130,106,308],10.2,19.5)
heading('Leave the stack removable during the first build')
para('Pass tie01–04 through the four numbered outer holes in Face, flush with its front. The long ties are 70.50 mm. Each takes a, b, c, then d between layers. The 26.55 mm ties 05–12 start flush under Deck and enter the blind sockets of the two spiral plates by 1.80 mm. Do a dry run, then remove everything above Face.',10.9)
para('Bond fixed seams first. Only bond rotating parts to their own shafts. A tiny drop at the hub is enough. Keep adhesive out of every frame bearing and between concentric shafts.',10.7,green)
page('Assembly   /   2 of 5','Build from the front face to the deck')
heading('1    Side branch and annual sleeve')
para('Seat rodA, rodS and rodT through the left side of Face. Let T protrude 4.50 mm in front. Slide Bpipe through B until its front projects 9.75 mm. Fit the four-spoke b1 on Bpipe at Z = 5.25. Fit a1 on A in mesh. Secure the wheel hubs to their own shafts once the pair rolls smoothly.')
para('Add shimA1 and r1 to A. On S put shimS1 below s1, then shimS2 and s2. On T put shimT1 below t1. Add shimA2 and BS1 on their respective axes. Slip on the four a posts, then Middle. Check the three meshes by gently turning Bpipe.')
table([['Z start','Mesh at this height','Check'],['5.25','b1 with a1','b1 clears the face'],['9.00','r1 with s1','A and S turn together through the mesh'],['12.75','s2 with t1','T remains free in Middle'],['21.75','b2 with c1 and l1','Both branches turn'],['25.125','c2 with d1 and l2 with m1','D and M extend through Return'],['33.75','b3 with e1','Each is on a separate inner shaft'],['37.50','d2 with e2','Epipe still turns on Ecore']],[77,184,283],10.2,18.5)
heading('2    Divide the motion at b2')
para('Insert rods C, D, L and M into Middle. Fit b2 flush with the end of Bpipe. Put c1 on C and l1 on L in mesh with b2. Add shimC1, then c2, and shimL1, then l2. Mesh d1 with c2. Put shimM1 under m1 and engage m1 with l2. Use the tables on pages 14–15 to set heights before securing hubs.')
heading('3    Add Return and the lunar shafts')
para('Run Bcore through Bpipe with 25.50 mm projecting in front. Put BS3 on Bcore. Add the b posts and Return. Seat Ecore just inside Return at Z = 28.80. Fit b3 on Bcore and e1 on Ecore, using the two wheels tested on 01. Secure each to its own core. Add Epipe around Ecore, starting at Z = 37.50. Fit e2 on Epipe. Add shimD1 and d2 on D. Place ES3 above e2.')
heading('4    Install the full Deck')
para('Fit the c posts. Guide D, M and Epipe into Deck2. D ends in the bearing. M and Epipe pass through. Add the eight short ties and insert rods N, O, P, Q, F, G, H and I from the rear. Check that each turns freely. The long output rods N and G reach Z = 78.75.',11)
page('Assembly   /   3 of 5','Set the lunar pin and slot')
heading('5    Make a freely rotating carrier')
para('Place e3 flat, then ES1, then e4. Line up the eight spokes. Center ES1 and bond its two faces to the two wheels. Keep the center hole clear. The carrier must spin around Epipe. Insert Kstep into the off-center hole in e4. Its broad end sits flush on the underside of e4. Bond the broad journal to e4 with its smaller journal offset radially away from E.')
para('Set the carrier on Epipe at Z = 46.50. On M install shimM2, m3, shimM3 and m2. Mesh m3 with e3. Fit shimN1 followed by n1 and shimF1 followed by f1. Engage m2 with n1 and e4 with f1 at Z = 50.25. Verify that Ecore, Epipe and the carrier remain independent.')
def wheelpic(k,X,Y,col):
 u,w=sz[k]['center'];shape(k,X+u*3.3,Y+w*3.3,3.3,fill=col,edge=ink,lw=.45)
Y=y-77
for X in (164,445):
 wheelpic('e5' if X==164 else 'e6',X-62,Y,'#ABD5CF')
 wheelpic('k1' if X==164 else 'k2',X-62+3.3*(37.5 if X==164 else 39.046875),Y,'#F0C589')
 circ(X-62+51*3.3,Y,4.4,copper,.6,copper)
 text(X,Y-93,'e5  +  k1     /     PIN' if X==164 else 'e6  +  k2     /     SLOT','bold',9.5,green,'mid')
y=Y-116
heading('6    Index the eccentric with the rear facing you')
para('Point the Kstep axis to the right of E. The upper journal is 1.547 mm farther out. Put Kpin in the small hole of k1, flush at the bottom and projecting 4.125 mm above the gear. Bond only the pin to k1. Slip k1 onto the large journal, pin up and pointing right in this view. Engage e5 and secure it to Epipe at Z = 54.00.')
para('Seat k2 on the small journal at Z = 57.75 with its slot over the pin. Mesh e6 and secure it to Ecore. Bond Kcap only to the journal tip with its lower face at Z = 61.238. Leave clearance above k2. The pin slides along the slot as the carrier turns. Both k wheels must spin freely on their journals.')
para('Dry-fit this group before bonding it. Stop if the pin touches a slot end, the two wheels rub or the cap pinches k2. Check the outward offset and remove stray filament from the slot.',10.8,green)
page('Assembly   /   4 of 5','Finish the rear calendar and eclipse trains')
heading('7    Add each row to both branches')
para('The sequence runs from Deck toward the rear. Numbers in the shaft tables on pages 16–17 give exact starting heights. Set a spacer before each gear where indicated. Wheels on the same lettered rod rotate together. Secure the hubs after checking mesh and axial clearance.')
table([['Z start','Upper branch, N','Lower branch, G'],['50.25','m2 engages n1 on N','e4 engages f1 on F'],['54.00','n3 on N engages o1 on O','f2 on F engages g1 on G'],['57.75','n2 on N engages p1 on P','g2 on G engages h1 on H'],['61.50','p2 on P engages q1 on Q','h2 on H engages i1 on I']],[76,234,234],10.5,22)
heading('8    Dry-fit the three stationary back pieces')
para('Place the remaining inboard shims and ES2. Slip the four d posts and the eight short-tie posts over their ties. Lower Keystone over Ecore. Lower SpiralN onto N, O, P and Q and SpiralG onto G, F, H and I. Grooves face you. The blind sockets on the back of each dial take the four corresponding short ties.')
para('With no pointers installed, turn the drive shaft slowly. Watch every mesh. If the mechanism binds, lift the last layer and check one stage at a time. Keep a trace of axial freedom in every rotating stack. Secure only the stationary posts and ties after this check. Leave the back removable if possible.')
heading('9    Set the rear pointers at zero')
para('Transfer the markings on pages 22–23 while the dials are bare. Align the shaft openings and keep the grooves clear. Fit handO, handQ and handI on the exposed ends of the matching rods at Z = 71.625. Install shimN5 and shimG4. Fit ReaderN and ReaderG at Z = 75.75. At zero, all five hands point toward the top of the instrument.')
table([['Readout','Pointer','Start position'],['Upper spiral','ReaderN','First cell of 235, innermost turn'],['Lower spiral','ReaderG','First cell of 223, innermost turn'],['Games and Callippic','handO and handQ','Start of sector 1'],['Exeligmos','handI','Start of the 0 h sector']],[154,154,236],10.3,18)
para('Set CursorN and CursorG aside until after the front is complete. They lift out under gravity when the assembly is inverted.',10.8,green)
page('Assembly   /   5 of 5','Fit the hands and turn the mechanism')
heading('10    Work from the front')
para('Remove the loose cursors and turn the frame over, supported clear of the rear pointers. The side branch is now on your right. Center Zodiac and scale354 on B. Fit NodeDial on T and attach the Node pointer to T. Use the marking pattern on page 24 and removable adhesive for the outer ring. Both main hands point up at zero.')
table([['From Face outward','Order along the shaft','Keep free'],['Outer Bpipe','Sun, BS2, phaseSun','Bcore inside the tube'],['Inner Bcore','Moon, Input','Bpipe around the shaft'],['phaseRod through Moon','phaseMoon, PS1, Moon arm, Phase','Rod rotates inside Moon']],[122,250,172],10.3,22)
heading('11    Fit the phase indicator')
para('The second hole in the Moon arm sits 30 mm above B at zero. Slide phaseRod through that hole. Attach phaseMoon and Phase to opposite ends of phaseRod with PS1 between phaseMoon and the arm. Engage phaseMoon with phaseSun before bonding Moon to Bcore. Point NEW along the outward direction of the arm and FULL opposite it.')
heading('12    Install the hand drive')
para('The ridged Input knob is part 03.51. Place its plain end against the Moon arm with the engraved arrow facing you. Its outer face sits flush with the end of Bcore, 25.50 mm out from Face. Fix it only to Bcore. Turn clockwise from the front. There is no spring or motor.')
para('Turn slowly through a full knob revolution. The Moon hand should make one revolution while the Sun hand advances a smaller amount. About 13.37 turns represent a model year on average. A stiff spot is a reason to stop. Check first-layer lips, bowed rods, excess adhesive and the eccentric before turning again.')
heading('13    Use the spiral followers')
para('Return to zero. Support the frame rear-up on blocks with the knob accessible below. Pass each cursor tip down through its reader slot and into the inner end of the matching groove. The broad head rests on the arm. Lift and reset the tip before it reaches the outer end. Remove both cursors before transport, inversion or reverse travel across zero.')
para('The viewer shows the intended motion. These projects passed digital checks. Printed tolerances, friction, adhesive joints and full-cycle operation still require testing.',10.7,green)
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
def ruler():
 text(34,64,'US LETTER   /   ACTUAL SIZE   /   VERIFY 100 mm','bold',8.4,green)
 rule(34,51,34+100*mm,51,ink,.75)
 for j in range(11):rule(34+j*10*mm,47,34+j*10*mm,55 if j in [0,10] else 52.5,ink,.65)
def decktemplate(title,keys,ax,ties,dx,dy,angle,note):
 page('1:1 join pattern',title);para(note,10.5);ruler()
 c.saveState()
 clip=c.beginPath();clip.rect(23,73,566,572);c.clipPath(clip,stroke=0)
 c.translate(306,359);c.rotate(angle);c.scale(mm,mm);c.translate(-dx,-dy)
 for j,k in enumerate(keys):
  u,v=sz[k]['center'];shape(k,u,v,1,fill='#EFF6F4' if j==0 else '#FCF4E6',edge=green if j==0 else copper,lw=.19)
 for a in list(ax)+list(ties):
  if isinstance(a,int):q=sz['tie%02d'%a];u,v=q['x'],q['y']
  else:u,v=[t*.75 for t in axes[a]]
  if abs(v-dy)>97:continue
  c.saveState();c.translate(u,v);c.rotate(-angle)
  text(0,-.88,('%02d'%a) if type(a)==int else a,'bold',2.52,copper if type(a)==int else ink,'mid')
  c.restoreState()
 c.restoreState()
decktemplate('Face1 and Face2',['Face1','Face2'],'ASTB',range(1,5),-10.5,0,-90,'Rear view rotated clockwise. The top of the mechanism points to the right on this sheet. Fit the two flat cuts together. Letters mark rotating axes, numbers mark fixed ties.')
decktemplate('Middle1 and Middle2',['Middle1','Middle2'],'ASTBCLMD',range(1,5),-10.5,-1,-90,'Rear view rotated clockwise. The top points to the right on this sheet. The split differs slightly from Face. Check A, S, T and B with the frame dry-fitted.')
decktemplate('Lower joint of the deck',['Deck1','Deck2'],'FGHIDME',list(range(1,5))+list(range(9,13)),0,-110,0,'Rear view, top toward the page title. Align Deck1 below Deck2. The drawing shows the joint and crops the far ends. Use the next page for the other seam.')
decktemplate('Upper joint of the deck',['Deck2','Deck3'],'NOPQDME',list(range(1,9)),0,60,0,'Rear view, top toward the page title. Align Deck3 above Deck2. Check that both joints stay flat. Keep the numbered holes clear for the short and long ties.')
def radial(a,r,t,size=2.5,col=ink):
 c.saveState();c.rotate(-a);text(0,r-size*.32,t,'bold',size,col,'mid');c.restoreState()
def dialframe(title,note):
 page('1:1 dial transfer',title);para(note,10.5);ruler()
 c.saveState();c.translate(306,358);c.scale(.75*mm,.75*mm)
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
  x,v=[one-two for one,two in zip(axes[ax],axes[a])];circ(x,v,3.7933,ink,.22)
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
c.translate(-32,0);c.setFillColor(HexColor(ink));c.wedge(-15,-15,15,15,0,180,stroke=0,fill=1);ring(15);circ(0,0,2.66,copper,.23)
for j,w in enumerate(['NEW','FIRST','FULL','LAST']):radial(-90*j,10,w,2.45,white if j==0 else copper if j%2 else ink)
c.restoreState()
assert num==24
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
 text(34,50,'Diagrams show the reference position. For the eccentric, use the pin and slot alignment on page 11.','body',9.5,gray)
assert len(mapped)==len(src['pairs'])==21
c.save()
Path('Downloads').mkdir(exist_ok=True)
with zipfile.ZipFile('Downloads/Antikythera-H2C.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 z.write(path,'Antikythera-H2C/00_Assembly_Guide.pdf')
 for t in stats:z.write(Path('H2C','75%')/t['file'],'Antikythera-H2C/'+t['file'])
with zipfile.ZipFile('Downloads/Antikythera-H2C.zip') as zipped:
 assert zipped.testzip()==None and len(zipped.namelist())==7
 assert zipped.read('Antikythera-H2C/00_Assembly_Guide.pdf')==path.read_bytes()
 for t in stats:assert zipped.read('Antikythera-H2C/'+t['file'])==(Path('H2C','75%')/t['file']).read_bytes()
print('Saved',path)
