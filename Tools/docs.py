from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit,ImageReader
from reportlab.lib.units import mm
from pathlib import Path
from math import *
from PIL import Image
import os,csv,json,io,re
os.chdir(Path(__file__).resolve().parents[1]); dest=Path('output/pdf');dest.mkdir(parents=True,exist_ok=True)
for k,v in [('body','Arial'),('bold','Arial Bold'),('serif','Georgia'),('mono','Courier New')]:
 fm.registerFont(TTFont(k,'/System/Library/Fonts/Supplemental/'+v+'.ttf'))
ink='#142834';teal='#156964';copper='#96512B';pale='#E6F1EF';grey='#49606A';cream='#F7F5EF';white='#FFFFFF'
d=json.load(open('Assembly.json'));parts=d['parts'];axes=d['axes']
def start(doc):
 global canvas,num,name
 name=doc;num=0;canvas=Canvas(str(dest/(doc+'.pdf')),pagesize=(620,850),pageCompression=1)
 canvas.setTitle("Jonathan Rothberg's 2026 Antikythera | "+doc);canvas.setAuthor('Antikythera project')
def txt(x,y,text,f='body',sz=11,col=ink,anchor='left'):
 canvas.setFillColor(HexColor(col));canvas.setFont(f,sz)
 {'left':canvas.drawString,'right':canvas.drawRightString,'center':canvas.drawCentredString}[anchor](x,y,str(text))
def rule(x,y,X,Y,col=teal,w=.65):
 canvas.setStrokeColor(HexColor(col));canvas.setLineWidth(w);canvas.line(x,y,X,Y)
def rect(x,y,w,h,col):
 canvas.setFillColor(HexColor(col));canvas.rect(x,y,w,h,stroke=0,fill=1)
def page(tag,title):
 global num,y
 if num:
  if y<37:print('OVERFLOW',name,num,y)
  canvas.showPage()
 num+=1
 rect(0,0,620,850,'#FCFBF8');rect(0,841,620,9,teal)
 txt(37,810,"JONATHAN ROTHBERG'S 2026 ANTIKYTHERA",'bold',9,teal);txt(583,810,name.upper()+'    /    '+tag.upper(),'bold',9,copper,'right')
 rule(37,794,583,794,'#A4B8B8');txt(37,753,title,'serif',25)
 if fm.stringWidth(title,'serif',25)>546:print('title wide',title)
 rule(37,42,583,42,'#A4B8B8');txt(37,25,'RESEARCH EDITION     /     12 DECEMBER 2026','bold',8,grey);txt(583,25,'%02d'%num,'bold',10,teal,'right')
 y=723
def para(s,sz=11.7,col=ink):
 global y
 for line in simpleSplit(s,'body',sz,545):
  txt(37,y,line,'body',sz,col);y-=sz*1.37
 y-=8
def heading(s):
 global y
 y-=6;txt(37,y,s,'bold',13,teal);y-=20
def table(rows,widths,fs=10,lh=20):
 global y
 y-=1
 for i,row in enumerate(rows):
  rect(37,y-lh+12,sum(widths),lh,ink if i==0 else (pale if i%2 else cream))
  x=37
  for s,w in zip(row,widths):
   font='bold' if i==0 else 'body';size=min(fs,(w-11)*fs/max(.1,fm.stringWidth(str(s),font,fs)))
   if size<7:print('small',s,size)
   txt(x+5,y-lh/2+8,s,font,size,white if i==0 else ink);x+=w
  y-=lh
 y-=13
def photo(f,x,t,w,h,bb=None):
 im=Image.open(f)
 if bb:im=im.crop(bb)
 a=min(w/im.width,h/im.height)
 canvas.drawImage(ImageReader(im),x+(w-a*im.width)/2,t-h+(h-a*im.height)/2,im.width*a,im.height*a)
def shot(f,h):
 global y
 photo('tmp/'+f+'.png',37,y+6,546,h,(0,106,1086,865));y-=h+13
def link(title,url):
 global y
 txt(37,y,title,'bold',11,teal);canvas.linkURL(url,(37,y-3,583,y+12),relative=0);y-=18
def end():
 if y<37:print('OVERFLOW',name,num,y)
 canvas.save()
start('Workshop')
page('01   |   Start','Build the comparison instrument')
para('Print one 168-part instrument with 41 gears. The default uses a 229-tooth main wheel. The second kit changes six wheels and uses exactly the same frame. Choose before bonding the shafts.',13)
shot('explode',283)
table([['Kit','Bambu Studio estimate','Use'],['229T • main folder','1,515 g  /  52.75 h','First build. Larger minimum tooth tips.'],['228T • Variant228','1,516 g  /  52.74 h','Second experiment. Tips as thin as 0.429 mm.'],['00 Fit • separate','28 g  /  1.15 h','Gauge, pins and an e1–b3 mesh.']],[124,150,272])
heading('What the checks establish')
para('This is an unbuilt prototype. All plates sliced on the X1 Carbon profile. Gear profiles, ideal motion and the reference pose were checked digitally. Flatness, friction, shaft stiffness, backlash and handling still need measurement. Allow for reprints.')
para('The open frame spans about 310 × 564 × 142 mm, including the projecting control. Work from the rear with the Metonic dial at the top. In this orientation the auxiliary train is on the left. All dimensions are millimetres.')
page('02   |   Calibration','Print plate 00 first')
heading('Set the process in Bambu Studio')
para('Open one 3MF at a time as geometry. Preserve object positions, orientation and 100% scale. Use an X1 Carbon, 0.4 mm nozzle, Generic PLA and 0.16 mm Optimal with four walls, 22% infill, Arachne, 0.15 mm elephant-foot compensation and no supports. Use no brim except on plate 19, where the test used an outer 4 mm brim and 0.12 mm gap. Check bed exclusions and the first layer in Preview.')
para('Use a calibrated, low-warp material and a clean flat plate. Inspect tall vertical rods before using them. Replace bowed prints. The supplied shafts are printable. A straight polished rod with matching measured diameter is a useful diagnostic substitute.')
heading('Gauge and test gears')
para('With the two slots below the holes, the five holes read left to right as below. Remove the brim or foot from the sample pegs. Deburr bearing holes gently. Measure actual diameters at both ends.')
table([['Test hole','Peg','Expected fit'],['7.24','7.00','Bonding fit for ordinary gear bores.'],['7.44','7.00','Journal turns freely in the frame.'],['8.44','8.00','B and E inner shaft bearing.'],['14.24','14.00','Attachment to the annual or mean Moon tube.'],['14.48','14.00','Outer tube bearing.'],['3.88 slot','3.30','The K pin slides without binding.'],['3.36 slot','2.62','Check the tip of the spiral follower.']],[106,85,355])
para('Stand the two 8 mm pegs in testBed at 40 mm centres. Mount teste1 and testb3 loose. Rotate through several full turns under light finger pressure. Look for a repeating tight spot, a free-spinning gap or a ridge at the first layer. Ream tight bores or correct the printer’s hole compensation and reprint 00. Never rescale one wheel.')
heading('Tools and consumables')
para('Use calipers, a square, a flat board, small clamps, a fine scraper, smooth files, removable tape, a fine paint pen and a gap-filling adhesive compatible with your filament. Use minimal adhesive with a fine applicator. Keep it out of bearings. A dry plastic-compatible lubricant is optional.')
page('03   |   Order','Lay out the bearing plates')
para('Print plates 01–20 of one kit. Refer to Templates for object positions before lifting parts. Mark each ID on masking tape. The 20_Spacing plate contains many similar pieces. Sort by height and bore as soon as the plate cools.')
heading('Datum and registration')
para('Set Face1 and Face2 front-down on a flat support with a central opening for Bcore. The front surface is Z = 0. Z increases towards the rear. Positive Y points to the upper spiral and X points right as viewed from the rear. Align split plate edges on the full-size drawings. Dry fit the rods through adjoining levels as a second alignment check before bonding the seams.')
table([['Level','Z range','Install and register'],['Face1 + Face2','0–6','Join at X = −79. Left wing carries A, S and T.'],['Middle1 + Middle2','22–28','Join at X = −81. Keep A, S, T and B coaxial.'],['Return','38–44','One plate. Smaller central bearing takes Bcore.'],['Deck1 + Deck2 + Deck3','55–61','Join at Y = −113 and 99. Check against all ties.'],['Keystone','88–94','Central bridge carries Ecore.'],['SpiralN / SpiralG','88–94','Grooves out. Blind sockets take short ties.']],[147,78,321])
heading('Permanent ties and removable plates')
para('The four 94 mm through-ties start flush at Face. Fit the matching a, b, c and d sleeve between successive plates. Their lengths are 16, 10, 11 and 27. Each of the eight shorter ties starts flush at the front of Deck and ends 2.4 mm inside a spiral. Each gets one 27 mm sleeve marked a.')
table([['Tie','Centre X, Y','Tie','Centre X, Y']]+[[f'{j:02}',f"{parts['tie%02d'%j]['x']:.2f}, {parts['tie%02d'%j]['y']:.2f}",f'{j+6:02}',f"{parts['tie%02d'%(j+6)]['x']:.2f}, {parts['tie%02d'%(j+6)]['y']:.2f}"] for j in range(1,7)],[75,198,75,198],10,17)
para('Only ties and posts are stationary. Do not bond the rotating rods into a frame. Temporarily clamp the stack and leave the rear plates removable until every stage turns.',10.8)
page('04   |   Z = 0–44','Install the input and the two branches')
heading('1   /   Side train and annual sleeve')
para('Seat rodA, rodS and rodT in Face1. Leave 6 mm of rodT projecting below the front surface for the node pointer. Slide Bpipe through the central bearing to Z = −13. Bond b1 to Bpipe at Z = 7. Mesh a1 and secure it to rodA. Its back is followed by shimA1 and r1. Place shimS1 and s1 on S so r1 and s1 meet at Z = 12. Add shimS2, s2, shimT1 and t1 for the Z = 17 pair.')
para('Fit BS1 above b1 and shimA2 above r1. Place the four a posts and lower Middle onto the ties. Check all four wheels and their mates under a slow turn of Bpipe. Hold mating flanks near the middle of their free play while adhesive sets. Do not bond Bcore to Bpipe.')
heading('2   /   Separate the two outputs of b2')
para('Install rods C, L, D and M from the rear of Middle. Fit b2 onto the back end of Bpipe. Mesh c1 to its right and l1 above left. Slide shimC1 and shimL1 into place. Install c2 and l2 above their respective first wheels. Set d1 and m1 into mesh, using shimM1 under m1. Bond gear bores only. C and L end inside Return. D and M pass through.')
table([['Z start','Left / calendar','Centre and right / Moon'],['7','a1 meshes b1','b1 attached to annual tube'],['12','r1 meshes s1','BS1 surrounds Bpipe'],['17','s2 meshes t1','Check axial play below Middle'],['29','l1 meshes b2','b2 also meshes c1'],['33.5','l2 meshes m1','c2 meshes d1']],[77,225,244])
heading('3   /   Prepare the return shafts')
para('Insert Bcore through Bpipe, leaving 34 mm at the front datum. Fit BS3 at Z = 33.5 on Bcore. Add the four b posts and Return. Seat the front of Ecore just inside Return at Z = 38.4. Check independent rotation of the inner B shaft and its sleeve. Each gear is 4 mm thick. Set depths with the stack list, not by clamping away the designed end float.')
page('05   |   Z = 45–71','Close the lunar return and carrier')
heading('4   /   Two concentric shafts at E')
para('Mesh e1 on Ecore with b3 on Bcore at Z = 45. Secure both to the inner shafts. The end of Bcore is flush with b3. Slide Epipe over Ecore, starting at Z = 50. Fit e2 to Epipe and mesh it with d2 on D after shimD1. Fit ES3 on the outer tube above e2. The central shafts must still turn independently of both outer tubes.')
heading('5   /   Fit the rear bearing deck')
para('Place the four c posts. Feed M, D and Epipe through Deck2 as the deck comes down. D ends inside the deck. Install ties 05–12 and rods F, G, H, I, N, O, P and Q in the indicated holes. The two output shafts G and N protrude to Z = 105. Place each rod’s first shim from the stack list before its first wheel.')
heading('6   /   Build the rotating platform on the bench')
para('Lay e3 flat, then centre ES1 between e3 and e4. Align spokes. Press Kstep through e4 from the rear with the large diameter seated flush at the front face of e4. The small upper journal must point radially outward, away from E. The two journal centres differ by 2.0625 mm. Bond the step to e4. Bond the two wheel faces to ES1 only. The entire platform must run freely around Epipe.')
para('Seat the platform on Epipe at Z = 62 and mesh m3 on M with e3. Use shimM2 beneath m3. Fit shimM3 and m2 above m3. At Z = 67, m2 must mesh with n1 and e4 with f1. Turn the annual tube slowly before fitting the lunar pin wheels. The carrier should turn backwards about 0.11258 turns per year viewed from the rear.')
heading('Checkpoint')
para('The carrier is a single rotating unit. Epipe, Ecore and the carrier have three separate angular velocities. A misplaced drop of adhesive across any two stops the train. Check the side of every wheel for rubbing and use a removable fixture to maintain the intended height.')
page('06   |   Z = 72–94','Set the eccentric and rear gearing')
shot('lunar',188)
heading('7   /   Pin and slot')
para('Bond Kpin into k1, flush on the front, projecting 5.5 mm towards the rear. Fit k1 freely over the large step and mesh it with e5. Fix e5 to Epipe. For the reference pose point the step offset, pin and slot to the right along +X from E. Slide k2 over the smaller journal and over the pin. Keep k2 free. Engage e6 and bond it only to Ecore. Fit Kcap on the journal tip with its bottom at Z = 81.65. Leave k2 free to turn.')
para('Check that the pin slides along the full slot without riding out. The pin centre moves from 15.94 to 20.06 mm from the k2 centre. These are running surfaces. The step and cap stay fixed to the platform.')
heading('8   /   Rear outputs')
table([['Z','Upper spiral N','Lower spiral G'],['72','n3 on N drives o1 on O','f2 on F drives g1 on G'],['77','n2 on N drives p1 on P','g2 on G drives h1 on H'],['82','p2 on P drives q1 on Q','h2 on H drives i1 on I']],[52,247,247])
para('Fit remaining shims and ES2. Slip the d posts and eight short-tie posts over their ties. Fit Keystone over Ecore, then SpiralN over N, O, P and Q and SpiralG over G, F, H and I. Register the eight blind sockets with the tie ends. Secure the stationary stack only after a smooth dry run. Maintain access for service.')
page('07   |   Readouts','Complete the instrument and test it')
heading('9   /   Register the scales')
para('Apply the full-size dial artwork in Templates or transfer the marks with a paint pen. Leave the grooves and every shaft hole clear. On the rear, fit handO, handQ and handI at Z = 95.5. Add shimN5 and shimG4, then the two slotted readers at Z = 101. At zero all five point up. The red sliders rest in the innermost ends of the grooves. Install them last with the rear facing up.')
heading('10   /   Front and phase differential')
para('Turn the frame over without the sliders. Attach Zodiac, NodeDial and one outer ring to the front, centred on their respective shafts. Use removable adhesive on the exchangeable ring. Its zero is at the top. Bond Node to T, then Sun, BS2 and phaseSun to the annual tube in increasing distance from Face. The Moon pointer goes on Bcore with its second bore 40 mm above B at zero.')
para('Slip phaseRod through Moon. The order from the viewer towards the mechanism is Phase, Moon, PS1, phaseMoon. Phase and phaseMoon are fixed to phaseRod. The rod turns inside the Moon pointer. Mesh phaseMoon with phaseSun before bonding Moon to Bcore and fitting Input. Use the arm’s outward direction as the phase index. Mark NEW there, FULL opposite and FIRST a quarter turn to the left on the face. This is an elongation dial.')
heading('11   /   Commission under hand power')
para('There is no spring. With the engraved arrow facing out, bond Input to Bcore only. Turn clockwise from the front. See the illustrated guide on page 12. Stop at the first sign of resistance and isolate the binding layer. The annual hand turns once and the node hand makes about 13.42 turns in a model year. With the rear up, support the frame on blocks clear of both hands and the control. Never rest it on the pointers.')
para('Lower each slider through the arm into the groove at the current radius. Lift and return it to the inner end before each track runs out. Remove sliders for transport, inversion and reverse travel near zero. Record play on reversal. Compare the first Saros after 223 model months and the Metonic return after 235. Physical performance is unverified.')
def stack(names):
 rows=[['ID','Moving group','Z start','Z end','OD / bore','Mount or action']]
 for a in sorted([a for a in parts.values() if a['group']=='main' and a['axis'] in names],key=lambda a:(names.index(a['axis']),a['z'])):
  od=a.get('od',0);b=a['bore'];fmt=lambda x:('%g'%x) if x else '–'
  rows.append([a['id'],a['axis'],('%g'%a['z']),('%g'%(a['z']+a['h'])),fmt(od)+' / '+fmt(b),a['fit'] or a['description']])
 table(rows,[83,94,60,60,86,163],9.1,16.1)
for label,ns in [('Front control and side branch',['year','moon','phase','A','S','T']),('Intermediate and lunar parts',['C','D','L','M','mean','return','carrier','K','J']),('Metonic and Games parts',['N','O','P','Q','cursorN']),('Saros and Exeligmos parts',['F','G','H','I','cursorG'])]:
 page('Stack register',label)
 para('All heights reference the front face at Z = 0. Shaft and sleeve diameters are in millimetres. A dash indicates an inapplicable diameter. Use the kit’s Parts.csv for full XY coordinates and gear counts.',10.8)
 stack(ns)
 para('A running bore turns freely. Bond spacers only to a member of the same moving group if needed for location. ES1 joins e3 to e4 and must remain free on Epipe. No shim may bridge independent shafts.',10.5,grey)
page('12   |   Operation','Turn the instrument by hand')
para('Face the Sun and Moon dial. The small ridged knob at its center is the only part you need to turn. Rotate it clockwise to advance time. The model has no spring, battery or motor.',13)
photo('tmp/case-knob.png',37,y+6,546,206,(275,304,841,683))
y-=218
para('The black arrow shows the turning direction. The silver circle in the middle is the end of the shaft.',10.5,grey)
heading('Find and install the knob')
para('Use Input from plate 18, Display. The knob is about 22 mm across and 16 mm long, with an 8.24 mm bore. Print it with the engraved end up. For contrast, fill the recessed arrow with a dark paint pen. Keep paint away from the bore.')
para('Slide the plain end onto the 8 mm Bcore shaft. Set the engraved face flush with the shaft end at Z = −34 mm. Bond only to Bcore. The Moon pointer shares this shaft. The outer Bpipe carries the Sun and must remain free to rotate independently.')
heading('Check the drive')
para('A complete turn moves the Moon pointer through one revolution. The Sun moves much less. About 13.37 knob turns make a model year on average. The exact advance varies as the lunar pin moves in its slot. Stop if anything binds. Lift the spiral sliders before they run out of track.')
heading('Try the same motion in the viewer')
para('Select Show knob and drag around the arrow, or press 1 turn. Full front returns to the full dial. Play supplies continuous simulated motion. The central input is a design choice based on a published hypothesis. This printed mechanism has yet to be tested by hand.')
link('Open the drive close-up','https://jmrothberg.github.io/Antikythera/Antikythera.html#drive')
end()
