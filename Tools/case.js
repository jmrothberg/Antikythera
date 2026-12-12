import * as T from 'three'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'

// One transcription for both bronze textures and the accessible reader.
// Coordinates are reflowed display positions in mm, never find coordinates.
// Under-dots follow uncertain readings. Brackets mark supplied letters.
const panels=[
 {name:'Upper star calendar',src:'IAM 3 · PP1',note:'Two columns above the zodiac. The opening includes winter. Several later lines record a star group becoming visible or disappearing.',w:324,h:103,size:8,cols:[9,11],rows:[
  [0,0,'[ΑΙΓΟΚΕΡΩΣ ΑΡΧ]ΕΤΑΙ ΑΝΑ[ΤΕΛΛΕΙΝ]','Capricorn begins to rise.','i.1'],
  [0,1,'[ΤΡΟΠΑΙ ΧΕΙ]Μ̣ΕΡΙΝΑ[Ι]','Winter solstice.','i.2'],
  [1,4,'ΤΑΥΡΟ̣Σ̣ Α̣ΡΧ̣Ε̣ΤΑΙ ΑΝΑΤΕΛΛΕΙΝ','Taurus begins to rise.','ii.5 · Μ'],
  [1,5,'ΛΥ̣ΡΑ Ε[ΠΙΤ]Ε̣Λ̣Λ̣Ε̣[Ι] ΕΣΠΕΡΙΑ','Lyra rises in the evening.','ii.6 · [Ν]'],
  [1,6,'ΠΛΕΙΑΣ ΕΠΙ[Τ]ΕΛΛΕΙ ΕΩΙ̣[Ο]Σ','The Pleiades rise at dawn.','ii.7 · Ξ'],
  [1,7,'ΥΑΣ ΕΠΙΤΕΛΛΕΙ ΕΩΙΑ','The Hyades rise at dawn.','ii.8 · Ο'],
  [1,8,'ΔΙΔΥΜΟΙ ΑΡΧΟΝΤΑΙ ΕΠΙΤΕΛΛΕΙ̣Ν̣','Gemini begin to rise.','ii.9 · Π'],
  [1,9,'ΑΕΤΟΣ ΕΠΙΤΕΛΛΕΙ ΕΣΠΕΡΙΟ[Σ]','The Eagle rises in the evening.','ii.10 · Ρ'],
  [1,10,'ΑΡΚΤΟΥΡΟΣ ΔΥΝΕΙ ΕΩΙ̣ΟΣ','Arcturus sets in the morning.','ii.11 · Σ']
 ]},
 {name:'Lower star calendar',src:'IAM 3 · PP2',note:'The left column begins in autumn, the right in summer. The names survive in different states. Most of the event for Orion is a proposed completion.',w:324,h:185,size:8.8,cols:[12,14],rows:[
  [0,0,'[ΧΗΛ]ΑΙ ΑΡΧΟΝΤΑΙ ΕΠΙΤ̣[Ε]Λ[Λ]ΕΙΝ','The Claws (Libra) begin to rise.','iii.1'],
  [0,1,'[ΙΣΗΜ]ΕΡ̣Ι̣Α̣ ΦΘ̣ΙΝΟΠ̣Ω̣ΡΙ̣ΝΗ','Autumn equinox.','iii.2'],
  [0,2,'[ΕΠΙ]ΤΕΛΛΟΥΣΙΝ [Ε]Σ̣Π̣ΕΡΙΟΙ','They rise in the evening.','iii.3'],
  [1,0,'ΚΑΡΚΙ[ΝΟΣ ΑΡΧΕΤΑΙ ΕΠΙΤΕΛΛΕΙΝ]','Cancer begins to rise.','iv.1'],
  [1,1,'[ΤΡΟΠΑΙ ΘΕΡΙΝΑΙ]','Summer solstice.','iv.2'],
  [1,2,'ΩΡΙ̣[ΩΝ ΕΠΙΤΕΛΛΕΙ ΕΩΙΟΣ]','Orion rises at dawn.','iv.3'],
  [1,3,'Κ̣ΥΩΝ̣ [ΕΠΙΤΕΛΛΕΙ ΕΩΙΟΣ]','The Dog (Sirius) rises at dawn.','iv.4'],
  [1,4,'ΑΕΤ[ΟΣ ΔΥΝΕΙ ΕΩΙΟΣ]','The Eagle sets in the morning.','iv.5']
 ]},
 {name:'Eclipse descriptions',src:'Iversen & Jones · 2019',note:'The solar entries run down the right of the Saros spiral. They include directions, sizes and colours. These are selected terms from separate entries.',w:134,h:87,size:9,cols:[7],rows:[
  [0,0,'ΑΠΟ ΒΟ[ΡΕΙΟΥ]','From the north or northeast.','6'],
  [0,1,'ΛΙΒΑ','Southwest.','8'],
  [0,2,'Μ̣ΕΣΑΙ','Medium in size.','8'],
  [0,3,'Μ̣ΕΛΑΝ','Black.','9'],
  [0,5,'ΧΡΩΜΑ','Colour.','17'],
  [0,6,'ΠΥΡΡΟΝ','Flame red.','18']
 ]},
 {name:'Front cover',src:'IAM 6 · Fragment G and offsets',note:'Planetary phases and periods. The numbers 462 and 442 are interpreted as years for Venus and Saturn. They do not establish how, or whether, planets were mechanically displayed.',w:342,h:632,size:13,cols:[36],rows:[
  [0,6,'ΕΞ ΑΡΧΗΣ','From the beginning.','3'],
  [0,7,'Ο ΔΕ ΦΩ̣[ΣΦΟΡΟΣ]','Phosphoros, the morning star (Venus).','4'],
  [0,8,'Υ̅Ξ̅Β̅','462. The Venus period relation.','6'],
  [0,9,'ΑΠΟΚΑΤΑΣΤΑΣΙΝ ΕΝ ΗΜΕΡ̣ΑΙΣ Φ̅[Π̅Δ̅]','A return in 5[84] days.','6'],
  [0,11,'ΑΠΟΣΤΗΜΑ ΕΝ ΗΜΕΡΑΙΣ Σ̅Κ̅Δ̅','A separation in 224 days.','8'],
  [0,12,'[Ε]ΣΠΕΡΙΝ̣ΟΝ ΣΤΗΡΙΓΜΟΝ','An evening stationary point.','9'],
  [0,14,'ΕΝ ΑΛΛΑΙΣ ΗΜΕΡΑΙΣ Ξ̅Η̅','In another 68 days.','11'],
  [0,17,'ΑΠΟ ΤΟΥ ΗΛΙΟΥ','From the Sun.','21'],
  [0,19,'Ο ΔΕ Φ̣Α̣ΕΘΩ̣Ν','Phaethon (Jupiter).','24'],
  [0,21,'ΑΠΟ ΤΟΥ ΕΣΠΕΡΙΝΟΥ̣ ΣΤΗΡΙΓΜΟΥ','From the evening station.','27'],
  [0,23,'ΓΙΝΕΤΑΙ ΚΑΤΑ ΔΙΑΜΕΤΡΟΝ','It reaches opposition.','32'],
  [0,25,'Υ̣̅Μ̅Β̅','442. The Saturn period relation.','33'],
  [0,28,'Κ̣ΑΤΑ ΔΙΑΜ̣[ΕΤΡΟΝ]','At opposition.','41']
 ]},
 {name:'Back cover',src:'IAM 5 · Parts I and II',note:'An account of the displays survives in part as reversed impressions. The back sheet is turned over when set beside the model so its inner face can be read.',w:342,h:632,size:13,cols:[36],rows:[
  [0,4,'ΤΟ ΣΦΑΙΡΙΟΝ','The little sphere.','I.15'],
  [0,5,'ΠΡΟΕΧΟΝ ΑΥΤΟΥ ΓΝΩΜΟΝΙΟΝ','A small pointer projecting from it.','I.16'],
  [0,7,'ΦΩΣΦΟΡΟΥ','Of the morning star.','I.19'],
  [0,8,'ΧΡΥΣΟΥΝ ΣΦΑΙΡΙΟΝ','A small golden sphere.','I.21'],
  [0,9,'ΥΠΕΡ ΔΕ ΤΟΝ ΗΛΙΟΝ','Beyond the Sun.','I.22'],
  [0,10,'ΑΡΕΩΣ ΠΥΡΟΕΝΤΟΣ','Of Mars, the fiery one.','I.23'],
  [0,12,'ΤΟΥ ΚΟΣΜΟΥ','Of the cosmos.','I.26'],
  [0,16,'ΤΗΙ ΕΛΙΚΙ ΤΜΗΜΑΤΑ Σ̅Λ̅Ε̅','235 divisions on the spiral.','II.3'],
  [0,17,'ΑΙ ΕΞΑΙΡΕΣΙΜΟΙ ΗΜΕΡΑΙ','The days to be left out.','II.4'],
  [0,19,'ΣΤΗΜΑΤΙΑ ΔΥΟ','Two small supports.','II.5'],
  [0,21,'Π̣ΕΡΟΝΗΝ','A pin.','II.15'],
  [0,23,'[ΓΝΩ]ΜΟΝΙΑ ΔΥΟ','Two little pointers.','II.17'],
  [0,25,'ΕΙ̣Σ̣ ΙΣΑ Σ̅Κ̅Γ̅','Into 223 equal parts.','II.20'],
  [0,26,'ΕΓΛΕΙΠΤΙΚΟΙ','Relating to eclipses.','II.22']
 ]}
]
export function reader(target,back){
 target.replaceChildren()
 for(const i of back?[4,2,3,0,1]:[3,0,1,4,2]){
  const a=panels[i],s=document.createElement('section')
  s.innerHTML='<h3>'+a.src+'</h3><h2>'+a.name+'</h2><p>'+a.note+'</p>'+
    a.rows.map(([,,gr,en,line])=>'<div class="reading"><small>'+line+'</small><span lang="grc">'+gr.replace(/\[.*?\]/g,'<em>$&</em>')+'</span><span>'+en+'</span></div>').join('')
  target.append(s)
 }
}
function texture(c){
 const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=8;return tex
}
function canvas(w,h){
 const c=document.createElement('canvas');c.width=w;c.height=h
 return c.getContext('2d')
}
function surface(wood){
 const c=canvas(512,1024),img=c.createImageData(512,1024),p=img.data
 let seed=4723
 const noise=()=>((seed=seed*16807%2147483647)/2147483647-.5)
 const {sin,cos}=Math
 for(let j=0,k=0;j<1024;j++)for(let i=0;i<512;i++,k+=4){
  const x=i+7*sin(j*.02+sin(i*.035))+13*sin(.01*j+i*.019)
  const v=sin(i*.02)*cos(j*.026)+.53*sin(.066*i+.04*j)+.25*sin(j*.119-i*.23)+.15*sin(.87*i+.56*j)
  const d=wood?12*sin(x*.39)+6*sin(x*.72)+11*sin(.102*x)+11*cos(.06*x)+noise()*27:9*v+noise()*34+2*sin(j*2)+17*sin(.005*i+.007*j)+20*cos(.0045*i-.003*j)
  let oxide=wood?0:Math.max(0,v-1.06+noise()*.65)*.82
  p[k]=(wood?99:172)+d-oxide*113;p[k+1]=(wood?49:126)+d*.78-oxide*23;p[k+2]=(wood?26:68)+d*.56+oxide*31;p[k+3]=255
 }
 c.putImageData(img,0,0);return texture(c.canvas)
}
function letters(a){
 const {w,h,size,cols,rows}=a,scale=h>400?3:5
 const c=canvas(w*scale,h*scale);c.scale(scale,scale)
 c.textBaseline='middle';c.font='500 '+size+'px Georgia, "Times New Roman", serif'
 const pad=w>330?20:w>200?15:4, cw=(w-2*pad)/cols.length
 function gap(x,y,length){
  if(length<8)return
  c.fillStyle='rgba(43,24,14,.46)'
  for(let k=0;k<length-2;k+=3.24)c.fillRect(x+k,y,2,.68)
 }
 for(let col=0;col<cols.length;col++){
  const x=pad+col*cw,gutter=cols.length>1?7:0,limit=cw-gutter
  for(let j=0;j<cols[col];j++){
   const y=pad+(j+.5)*(h-2*pad)/cols[col],row=rows.find(r=>r[0]===col&&r[1]===j)
   if(!row){
    // Only short, regular omission marks. Never synthesize missing Greek.
    const n=h>400?3:1
    for(let z=0;z<n;z++)gap(x,y+5*(z-(n-1)/2),limit)
    continue
   }
   const t=row[2],len=c.measureText(t).width,ratio=Math.min(1,limit/len)
   let start=h>400?(limit-len*ratio)*(.29+.13*(j%4)):0
   gap(x,y,start-4);gap(x+start+len*ratio+4,y,limit-start-len*ratio-4)
   c.save();c.translate(x+start,y);c.scale(ratio,1)
   for(const run of t.split(/(\[.*?\])/).filter(Boolean)){
    c.fillStyle='#ebbf74';c.fillText(run,0,.46)
    c.fillStyle=run.startsWith('[')?'#245357':'#211912';c.fillText(run,0,0)
    c.translate(c.measureText(run).width,0)
   }
   c.restore()
  }
 }
 return texture(c.canvas)
}

export function makeCase(scene){
 const root=new T.Group(),body=new T.Group(),front=new T.Group(),rear=new T.Group()
 scene.add(root);root.add(body,front,rear)
 const cx=-7,cy=-41,cz=37
 const mat=(color,metalness=.58,roughness=.48,map=null)=>new T.MeshStandardMaterial({color,metalness,roughness,map})
 const wood=mat(0xffffff,.03,.64,surface(true)),metal=surface(false),bronze=mat(0xffffff,.56,.45,metal)
 const edge=mat(0xecba6f,.72,.36),line=mat(0x5b351d),dark=mat(0x3d6462,.54,.38),backing=mat(0x996038)
 function add(g,geo,m,x,y,z){
  const obj=new T.Mesh(geo,m);obj.position.set(x,y,z);obj.receiveShadow=true;obj.castShadow=true;g.add(obj);return obj
 }
 function box(g,m,x,y,z,w,h,d,r=0){
  return add(g,r?new RoundedBoxGeometry(w,h,d,2,r):new T.BoxGeometry(w,h,d),m,x,y,z)
 }
 function rim(g,x,y,z,w,h,m,b){
  for(let sign of [-1,1]){
   box(g,m,x+sign*w/2,y,z,b,h+b,b)
   box(g,m,x,y+sign*h/2,z,w,b,b)
  }
 }
 function ring(x,y,z,r,b,m=edge){
  add(body,new T.TorusGeometry(r,b,8,192),m,x,y,z)
 }
 function rivet(g,x,y,z){
  const stud=add(g,new T.SphereGeometry(2.8,16,10),edge,x,y,z);stud.scale.z=.52;return stud
 }
 function inscription(g,i,x,y,z,sign){
  const p=panels[i]
  const obj=add(g,new T.PlaneGeometry(p.w,p.h),new T.MeshBasicMaterial({map:letters(p),transparent:true,depthWrite:false,alphaTest:.08,toneMapped:false}),x,y,z)
  obj.castShadow=false;obj.receiveShadow=false
  if(sign<0)obj.rotation.y=Math.PI
 }
 // A plain four-rail frame, 348 × 638 × 166 with two 4 mm sheets.
 for(let s of [-1,1]){
  box(body,wood,cx+s*168,cy,cz,12,638,166,1.7)
  box(body,wood,cx,cy+s*313,cz,324,12,166,1.7)
  for(let t of [-1,1]){
   box(body,backing,cx+s*173.9,cy,cz+t*71,1.4,634,5,.5)
   box(body,edge,cx+s*174,cy,cz+t*66,1,632,1.2)
   for(let y of [cy-295,cy,cy+295])rivet(body,cx+s*174.3,y,cz+t*71).rotation.y=Math.PI/2
  }
  rim(body,cx,cy,cz+s*82.9,331,621,edge,1.1)
 }
 function plate(y,h,z,sign,holes){
  const shape=new T.Shape()
  shape.moveTo(-162,-h/2);shape.lineTo(162,-h/2);shape.lineTo(162,h/2);shape.lineTo(-162,h/2);shape.closePath()
  for(const [a,b,r] of holes){
   const hole=new T.Path();hole.absarc(a-cx,b-y,r,0,Math.PI*2,true);shape.holes.push(hole)
   ring(a,b,z,r+1.45,.8);ring(a,b,z,r+3.2,.28,line)
  }
  const geo=new T.ExtrudeGeometry(shape,{depth:1.3,bevelEnabled:false,curveSegments:96})
  const pos=geo.getAttribute('position'),uv=geo.getAttribute('uv')
  for(let i=0;i<pos.count;i++)uv.setXY(i,pos.getX(i)/324+.5,pos.getY(i)/h+.5)
  add(body,geo,bronze,cx,y,sign>0?z-1.3:z)
  rim(body,cx,y,z,318,h-6,line,.65)
  rim(body,cx,y,z+sign*.25,315,h-9,edge,.55)
  for(let sx of [-1,1])for(let sy of [-1,1])rivet(body,cx+sx*153,y+sy*(h/2-9),z)
 }
 plate(0,323,-1.55,-1,[[0,0,118],[-138.5,99,22.5]])
 plate(214,103,-1.55,-1,[]);plate(-255,185,-1.55,-1,[])
 inscription(body,0,cx,214,-1.8,-1);inscription(body,1,cx,-255,-1.8,-1)
 // Leave the shaft clear. The dark field masks the open spokes of the workshop face.
 const shield=add(body,new T.RingGeometry(7.3,93.8,192),dark,0,0,-.7)
 shield.rotation.y=Math.PI
 for(const r of [20,23,84,90])ring(0,0,-.9,r,.42)
 plate(cy,613,95.45,1,[[6.025689,125.65468,116.55],[0,-206.7,116.55]])
 inscription(body,2,67,-44,95.7,1)
 for(const [g,i] of [[front,3],[rear,4]]){
  box(g,bronze,0,0,0,342,632,4,.9)
  rim(g,0,0,-2,330,620,line,.9);rim(g,0,0,-2,325,615,edge,1.3)
  inscription(g,i,0,0,-2.25,-1)
 }
 function place(style,isBack){
  front.visible=style==='closed'||(style==='beside'&&!isBack)
  rear.visible=style==='closed'||(style==='beside'&&isBack)
  const x=style==='beside'?cx+395:cx
  front.position.set(x,cy,style==='closed'?-48:cz)
  rear.position.set(x,cy,style==='closed'?122:cz)
  rear.rotation.y=style==='beside'?Math.PI:0
 }
 return {root,place,body}
}
