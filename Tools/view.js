import {makeCase,reader} from './case.js'
import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
import {gunzipSync} from 'fflate'
const $=id=>document.getElementById(id),space=$('space'),tau=2*Math.PI,{sin,cos,abs,atan2}=Math,frac=x=>x-Math.floor(x)
if(!document.createElement('canvas').getContext('webgl2')){$('status').style.left='10%';$('status').textContent='Enable WebGL 2 to run this model, or open the GLB in a 3D viewer.';throw Error('WebGL 2 required')}
const bin=gunzipSync(Uint8Array.from(atob(B64),v=>v.charCodeAt(0))),scene=new T.Scene(),cam=new T.OrthographicCamera(-300,300,300,-300,1,5000),render=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true})
render.setPixelRatio(Math.min(devicePixelRatio,2));space.prepend(render.domElement)
const ctl=new OrbitControls(cam,render.domElement);ctl.enableDamping=true;ctl.dampingFactor=.16;ctl.minZoom=.22;ctl.maxZoom=26;ctl.zoomToCursor=true
const env=new T.PMREMGenerator(render);scene.environment=env.fromScene(new RoomEnvironment(),.035).texture;scene.environmentIntensity=.58
render.shadowMap.enabled=true;render.shadowMap.type=T.PCFSoftShadowMap
render.toneMapping=T.ACESFilmicToneMapping;render.toneMappingExposure=1.08
const patina=document.createElement('canvas');patina.width=patina.height=768
const ctx=patina.getContext('2d'),pixels=ctx.createImageData(768,768)
let seed=23;function uniform(){seed=seed*16807%2147483647;return seed/2147483647}
for(let j=0;j<768;j++)for(let i=0;i<768;i++){
 let r=Math.hypot(i-384,j-384),b=227+10*sin(r*2.9)+7*sin(i*.03)*cos(j*.05)+20*(uniform()-.5)+6*cos(r*.7)
 let k=(j*768+i)*4;pixels.data.set([b,b,b,255],k)
}
ctx.putImageData(pixels,0,0)
const metal=new T.CanvasTexture(patina);metal.colorSpace=T.SRGBColorSpace;metal.anisotropy=8

for(let [x,y,z,p,c] of [[-500,600,650,2,0xffedd7],[300,40,-480,1.8,0xffe4bf],[500,-400,500,.64,0xc7dcff]]){
 const l=new T.DirectionalLight(c,p);l.position.set(x,y,z);scene.add(l)
 if(p>1){l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-390,right:390,top:390,bottom:-390,near:20,far:1820});l.shadow.normalBias=.21;l.shadow.bias=-.00014;l.shadow.camera.updateProjectionMatrix()}}
const palette={frame:0x294245,steel:0xaab7b6,blue:0x36888a,gold:0xe5ac59,bronze:0xb97135,moon:0xd9ded2,copper:0xd48756,red:0xed5d36,dark:0x142f36,phase:0xfce6b9,dial:0xc18f53}
const model={},parts=D.parts,entries=Object.values(parts).filter(a=>a.group!=='test')
const labels={Input:'Hand drive',Bcore:'Inner Moon shaft',Bpipe:'Annual sleeve',b1:'Main wheel',b2:'Annual drive',a1:'Side transmission',e3:'Apsidal carrier',e4:'Saros drive',e5:'Mean Moon input',e6:'Variable Moon return',e1:'Lunar return',b3:'Moon output',k1:'Pin wheel',k2:'Slotted follower',r1:'Fragment D trial',d2:'Sidereal multiplier',n1:'Metonic drive',n3:'Games drive',q1:'Callippic output',o1:'Games output',i1:'Exeligmos output',g1:'Saros output',m3:'Carrier drive',t1:'Draconic trial'}
for(const a of entries){
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(bin.buffer,bin.byteOffset+a.offset,a.nv*3),3))
 g.setIndex(new T.BufferAttribute(new Uint32Array(bin.buffer,bin.byteOffset+a.offset+a.nv*12,a.nf*3),1));g.computeVertexNormals()
 const material=new T.MeshStandardMaterial({color:palette[a.color],metalness:a.color==='frame'?.46:.69,roughness:a.role==='wheel'?.33:.49,flatShading:true})
 const pos=g.attributes.position;const uv=new Float32Array(a.nv*2),extent=Math.max(...a.xy)
 for(let i=0;i<a.nv;i++){uv[2*i]=.5+pos.getX(i)/extent;uv[2*i+1]=.5+pos.getY(i)/extent}
 g.setAttribute('uv',new T.BufferAttribute(uv,2))
 // Pigment in the arrow recess matches the optional workshop paint fill.
 if(a.id==='Input'){
  const rgb=new Float32Array(pos.count*3).fill(1)
  for(let i=0;i<pos.count;i++)if(abs(pos.getZ(i)-.88)<.001)rgb.fill(.045,3*i,3*i+3)
  g.setAttribute('color',new T.BufferAttribute(rgb,3));material.vertexColors=true
 }
 if(['wheel','dial','hand'].includes(a.role)){material.map=metal;material.roughness=.42}
 const m=new T.Mesh(g,material);m.castShadow=m.receiveShadow=true;model[a.id]=m;scene.add(m);m.name=a.id
 if(a.role==='wheel'){
  const edge=new T.EdgesGeometry(g,40);let line=new T.LineSegments(edge,new T.LineBasicMaterial({color:0xffdf9c,transparent:true,opacity:.10}));m.add(line)
 }
}
function decal(id,r,z,front,draw){
 const can=document.createElement('canvas');can.width=can.height=r>60?2048:512
 const c=can.getContext('2d');c.translate(can.width/2,can.width/2);c.scale(can.width/(2*r),can.width/(2*r));c.fillStyle='#201f19';c.textAlign='center';c.textBaseline='middle'
 draw(c,(s,theta,rr,size,col='#24211b',bold='500')=>{c.save();c.rotate(theta);c.font=bold+' '+size+'px Georgia';c.fillStyle=col;c.fillText(s,0,-rr);c.restore()})
 let tex=new T.CanvasTexture(can);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=8
 let p=new T.Mesh(new T.PlaneGeometry(r*2,r*2),new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false,alphaTest:.2}));p.position.z=z;p.rotation.y=front?Math.PI:0;model[id].add(p)
}
// The fourth month is doubled in year 11 (IAM 4, Table 4.1 and n. 57).
// Extending it to the other six intercalations is a display hypothesis.
const months=[],greek='ΦΟΙΝΙΚΑΙΟΣ ΚΡΑΝΕΙΟΣ ΛΑΝΟΤΡΟΠΙΟΣ ΜΑΧΑΝΕΥΣ ΔΩΔΕΚΑΤΕΥΣ ΕΥΚΛΕΙΟΣ ΑΡΤΕΜΙΣΙΟΣ ΨΥΔΡΕΥΣ ΓΑΜΕΙΛΙΟΣ ΑΓΡΙΑΝΙΟΣ ΠΑΝΑΜΟΣ ΑΠΕΛΛΑΙΟΣ'.split(' ')
for(let j=1;j<=19;j++)'Phoinikaios Kraneios Lanotropios Machaneus Dodekateus Eukleios Artemisios Psydreus Gameilios Agrianios Panamos Apellaios'.split(' ').forEach((name,k)=>{
 months.push([j,name,greek[k]])
 if(k===3&&[1,3,6,9,11,14,17].includes(j))months.push([j,name+' II',greek[k]])
})
const casedDecals=[]
function buildCaseLabels(){
 // The ordinary view retains numbered cells and English orientation aids.
 for(const id of ['Zodiac','SpiralN']){
  const regular=model[id].children.at(-1),front=id==='Zodiac'
  decal(id,front?108:116,front?-.06:6.04,front,(c,f)=>{
   if(front){
    const signs='[ΚΡΙΟΣ] [ΤΑΥΡΟΣ] [ΔΙΔΥΜΟΙ] [ΚΑΡΚΙΝΟΣ] [ΛΕΩΝ] [ΠΑΡΘ]ΕΝΟΣ̣ ΧΗΛΑΙ ΣΚ̣ΟΡΠΙ̣ΟΣ [ΤΟΞΟΤΗΣ] [ΑΙΓΟΚΕΡΩΣ] [ΥΔΡΟΧΟΟΣ] [ΙΧΘΥΕΣ]'.split(' ')
    signs.forEach((s,i)=>f(s,tau*(i+.5)/12,99,4.7,'#ffe2ab'))
    return
   }
   c.strokeStyle='#614528';c.lineWidth=1.32;c.beginPath()
   for(let i=0;i<=2000;i++){let th=tau*5*i/2000,r=81+31*i/2000;c.lineTo(r*sin(th),-r*cos(th))}c.stroke()
   c.font='2px Georgia';c.fillStyle='#291f12'
   months.forEach((a,i)=>{
    const theta=tau*(i+.5)/47,r=81+31*(i+.5)/235
    c.save();c.rotate(theta);c.fillText(a[2],0,3-r,r*.117);c.restore()
   })
   for(let r of [18,78,114.8]){c.beginPath();c.arc(0,0,r,0,tau);c.lineWidth=.48;c.stroke()}
   f('Σ̅Λ̅Ε̅',0,46,10)
   for(let name of ['O','Q']){
    c.save();c.translate(D.axes[name][0]-D.axes.N[0],0)
    c.beginPath();c.arc(0,0,14,0,tau);c.lineWidth=.6;c.stroke()
    for(let j=0;j<4;j++){
     let a=(name==='O'?-1:1)*tau*j/4
     f('ΑΒΓΔ'[j],a+(name==='O'?-1:1)*tau/8,10,3.3)
     c.beginPath();c.moveTo(6*sin(a),-6*cos(a));c.lineTo(14*sin(a),-14*cos(a));c.stroke()
    }
    c.restore()
   }
  })
  casedDecals.push([regular,model[id].children.at(-1)])
 }
}
for(let [id,u,tr] of [['SpiralN',235,5],['SpiralG',223,4]]){
 decal(id,116,6.04,false,(c,f)=>{
  c.strokeStyle='#614528';c.lineWidth=1.32;c.beginPath()
  for(let i=0;i<=2000;i++){let th=tau*tr*i/2000,r=81+31*i/2000;c.lineTo(r*sin(th),-r*cos(th))}c.stroke()
  for(let i=0;i<u;i++){
   let a=tau*(i+.5)*tr/u,r=81+31*(i+.5)/u;let txt=id==='SpiralG'?D.ep[i+1]:''
   f((i+1)+(txt?' '+txt:''),a,r-3.05,txt?2.24:2.1,txt?'#72271d':'#382814','bold')
  }
  c.strokeStyle='#52391a';for(let r of [18,78,114.8]){c.beginPath();c.arc(0,0,r,0,tau);c.lineWidth=.48;c.stroke()}
  f(id==='SpiralN'?'METONIC':'SAROS',0,47,9)
  f(id==='SpiralN'?'235 MONTHS   /   19 YEARS':'223 MONTHS   /   4 TURNS',0,36,3.8)
  f(id==='SpiralN'?'FIVE TURNS':'ECLIPSE POSSIBILITIES',0,-48,4.2)
  let axes=id==='SpiralN'?['O','Q']:['I']
  for(let name of axes){
   let x=D.axes[name][0]-D.axes[id.slice(-1)][0];c.save();c.translate(x,0)
   let v=name==='I'?3:4;c.beginPath();c.arc(0,0,14,0,tau);c.lineWidth=.6;c.stroke()
   for(let j=0;j<v;j++){let a=(name==='O'?-1:1)*tau*j/v;f(name==='I'?['0','+8','+16'][j]:String(j+1),a+(name==='O'?-1:1)*Math.PI/v,10,3.3)
    c.beginPath();c.moveTo(6*sin(a),-6*cos(a));c.lineTo(14*sin(a),-14*cos(a));c.stroke()}
   f({O:'GAMES',Q:'CALLIPPIC',I:'EXELIGMOS'}[name],0,-18,3.4);c.restore()
  }
 })
}
decal('Zodiac',108,-.06,true,(c,f)=>'ARIES TAURUS GEMINI CANCER LEO VIRGO LIBRA SCORPIO SAGITTARIUS CAPRICORN AQUARIUS PISCES'.split(' ').forEach((s,i)=>f(s,tau*(i+.5)/12,99,4.3,'#f5cf91')))
for(let n of [354,355,365])decal('scale'+n,117,-.05,true,(c,f)=>{for(let j=0;j<n-5;j+=10)f(String(j),tau*j/n,111.35,2.5)})
decal('Phase',15,-.08,true,(c,f)=>{c.fillStyle='#142128';c.beginPath();c.arc(0,0,15,Math.PI,2*Math.PI);c.fill();['NEW','FIRST','FULL','LAST'].forEach((x,i)=>f(x,-tau*i/4,10.5,2.8,i===0?'#eee0b8':'#ae6e32','bold'))})
function solve(t){
 let y=t*tau,h=-y*64/38,mean=-y*254/19,carrier=-y*477/4237,K=2*carrier-mean,k=K-carrier,d=atan2(2.0625*sin(k),18-2.0625*cos(k)),moon=-mean+d,A=-y*parts.b1.teeth/48,S=-A*63/parts.s1.teeth,F=-carrier*188/53,G=-F*30/54
 return {year:y,fix:0,A,S,T:-S*parts.s2.teeth/parts.t1.teeth,L:h,C:h,D:-2*h,M:-h*53/96,mean,carrier,K,J:K+d,moon,return:-moon,phase:2*moon-y,N:-y*5/19,P:y*5/76,Q:-y/76,O:y/4,F,G,H:-G/3,I:G/12,d}
}
let t=0,mode='train',frame=false,faces=false,isolated=false,selection='e3',on=false,sep=0,scale=354,span=600,wide=450,hover=false
function mark(){
 let a=parts[selection],mates=D.pairs.filter(e=>e.includes(selection)).flat().filter(i=>i!==selection)
 $('part').value=a.id
 $('card').innerHTML='<h2>'+a.id+' &nbsp; '+(labels[a.id]||a.role)+'</h2><p>'+(a.teeth?a.teeth+' teeth &nbsp; · &nbsp; m '+Number(a.module.toFixed(5))+' mm<br>Meshes with '+mates.join(', ')+'<br>':'')+ (a.bore?'Bore Ø '+a.bore.toFixed(2)+' mm &nbsp; · &nbsp; ':'')+'Z '+a.z.toFixed(2)+' → '+(a.z+a.h).toFixed(2)+' mm<br>'+(a.description||a.role)+(a.fit?' · '+a.fit:'')+'</p><a class="compact" href="'+a.file+'">STL ↗</a> &nbsp; <a class="compact" href="Plates/'+D.plates[selection]+'.3mf">Plate '+D.plates[selection].replace('_',' ')+' ↗</a>'
 for(let a of entries)model[a.id].material.emissive.set(a.id===selection&&a.id!=='Input'?0x61370e:0)
}
for(let a of [...entries].sort((a,b)=>(a.role!=='wheel')-(b.role!=='wheel')||a.id.localeCompare(b.id,'en',{numeric:true})))$('part').add(new Option(a.id+'    ·    '+(labels[a.id]||a.role),a.id))
function show(){
 const train=['K','J','mean','return','carrier'],friends=D.pairs.filter(e=>e.includes(selection)).flat()
 for(let a of entries){
  let yes=true
  if(['post','tie','frame'].includes(a.role))yes=frame
  if(['hand','slider','dial'].includes(a.role)||a.id.startsWith('phase')||a.id==='PS1')yes=faces
  if(a.id.startsWith('scale'))yes=faces&&a.id==='scale'+scale
  if(mode==='lunar'&&!frame)yes=train.includes(a.axis)&&a.z>=62
  if(isolated)yes=a.id===selection||friends.includes(a.id)
  model[a.id].visible=yes
 }
 for(let [id,v] of [['frame',frame],['faces',faces],['solo',isolated]]){$(id).classList.toggle('on',v);$(id).setAttribute('aria-pressed',String(v))}
}
function resize(){
 let x=space.clientWidth,y=space.clientHeight,ratio=x/y;render.setSize(x,y,false)
 let h=Math.max(span,wide/ratio)/2;cam.top=h;cam.bottom=-h;cam.left=-h*ratio;cam.right=h*ratio;cam.updateProjectionMatrix()
}
new ResizeObserver(()=>{resize();dirty=true}).observe(space)
let carrierFocus=0,enclosure=null,cased=false,backSide=false,lid='open',turning=null,grip=null
const caseViews=['front','rear','all','drive']
const presets={
 train:[-13,-42,43,515,222,890,690,490,'e3','01   /   41 WHEELS'],
 front:[-24,6,18,-420,438,-1000,360,379,'Input','02   /   SUN & MOON'],
 rear:[-7,-51,37,0,0,1000,773,424,'SpiralG','03   /   CYCLE DIALS'],
 lunar:[28,-40,76,255,-330,1000,151,186,'k2','04   /   LUNAR ANOMALY'],
 explode:[-10,-38,45,860,365,430,858,896,'e4','05   /   AXIAL SEPARATION'],
 all:[-7,-51,37,480,225,930,823,540,'ReaderN','06   /   FULL ASSEMBLY'],
 drive:[0,0,-32,0,0,-1000,108,102,'Input','07   /   HAND DRIVE']
}
const notes={
 train:'The blue side train tests one disputed use of Fragment D. Select a gear to inspect its plate and tooth count.',
 front:'The knob and Moon hand turn together on Bcore. The Sun has a separate sleeve. Front scales are interchangeable.',
 rear:'S and L mark solar and lunar possibilities. Lowercase denotes reconstruction. Lift the physical cursors at cycle boundaries.',
 lunar:'The carrier turns while the pin slides. A 2.0625 mm offset on an 18 mm arm produces a ±6.58° correction.',
 explode:'The layer spacing is exaggerated. Shaft lengths stay fixed. Turn the frame on to see the bearings.',
 all:'Reference zero is a workshop setting. It has no assigned ancient date.',
 drive:'The copper Input on plate 18 is bonded only to the 8 mm Bcore shaft. Keep the outer Bpipe free. One model year averages 13.37 knob turns. This input position is a reconstruction.'
}
function caseUI(){
 $('case').classList.toggle('on',cased);$('case').setAttribute('aria-pressed',String(cased))
 $('caseFlag').textContent=cased?'On':'Off'
 $('layers').hidden=cased
 if(cased&&!enclosure){enclosure=makeCase(scene);buildCaseLabels()}
 if(enclosure)enclosure.root.visible=cased
 for(const [regular,gr] of casedDecals){regular.visible=!cased;gr.visible=cased}
 for(const b of document.querySelectorAll('[data-lid]')){
  let active=b.dataset.lid===lid;b.classList.toggle('on',active);b.setAttribute('aria-pressed',String(active))
 }
 orientCase()
}
function orientCase(){
 backSide=cam.position.z>ctl.target.z
 if(cased)enclosure.place(lid,backSide)
 $('overlay').textContent=cased?'CASE ESTIMATE   /   '+(backSide?'REAR':'FRONT')+(lid==='beside'?' + COVER':lid==='closed'?' · CLOSED':mode==='drive'?' · DRIVE':''):presets[mode][9]
 $('note').textContent=cased&&mode!=='drive'?'Estimated wooden case with bronze plates. '+(lid==='closed'?(backSide?'The back inscription faces inward. Use Beside to read it.':'The planetary inscription faces outward.'):'Use Inscriptions for the Greek and English readings.'):notes[mode]
 $('handNote').textContent=lid==='closed'?'Open the covers to reach the front knob. Show knob opens them. Play and 1 turn simulate the drive.':mode==='drive'?'Drag the copper knob in a circle. Clockwise advances time. The Moon shaft takes about 13.37 turns per model year.':'Turn the copper center knob clockwise from the front. Play simulates turning it by hand.'
}
function poseView(){
 // Match the open front view to the image used in link previews.
 const pair=lid==='beside'
 const [x,y,z,dx,dy,dz,h,w]=mode==='front'&&cased?
   [-7,-51,37,0,0,-1000,773,424]:presets[mode]
 span=h;wide=pair?860:w
 ctl.target.set(pair?190.5:x,y,z)
 cam.zoom=1;cam.position.set(dx,dy,dz).add(ctl.target)
 ctl.update();resize()
}
let presetCamera=null
function recordPose(){
 presetCamera={target:ctl.target.clone(),eye:cam.position.clone(),span,wide,zoom:cam.zoom}
}
function stillAtPreset(){
 const pose=presetCamera
 return pose&&pose.target.distanceTo(ctl.target)<.001&&pose.eye.distanceTo(cam.position)<.001&&
   pose.span===span&&pose.wide===wide&&pose.zoom===cam.zoom
}
function view(v){
 if(!caseViews.includes(v)){cased=false;lid='open'}
 if(v==='drive')lid='open'
 carrierFocus=0;mode=v;isolated=false;sep=v==='explode'?1:0
 frame=caseViews.includes(v);faces=frame||v==='explode'
 selection=presets[v][8]
 $('sep').value=sep*100;$('dist').textContent=sep*100+'%'
 $('drive').classList.toggle('on',v==='drive');$('drive').textContent=v==='drive'?'Full front':'Show knob'
 $('drive').setAttribute('aria-pressed',String(v==='drive'))
 document.querySelectorAll('[data-v]').forEach(b=>b.classList.toggle('on',b.dataset.v===v))
 poseView();recordPose();caseUI();mark();show();move()
}
// The case is a layer. Never rewind the camera or clock to a saved view.
function changeCase(enable,next='open'){
 const resizePair=(lid==='beside')!==(next==='beside')
 const frameFront=enable!==cased&&mode==='front'&&stillAtPreset()
 cased=enable;lid=next
 if(!caseViews.includes(mode)||isolated||sep||(!faces&&enable)||(!frame&&enable)){
  view(caseViews.includes(mode)&&mode!=='drive'?mode:'front');return
 }
 if((mode==='drive'&&next!=='open')||resizePair){view(cam.position.z>ctl.target.z?'rear':'front');return}
 if(frameFront){poseView();recordPose()}
 caseUI();show()
}
$('case').onclick=()=>changeCase(!cased)
for(const b of document.querySelectorAll('[data-lid]'))b.onclick=()=>{
 const next=b.dataset.lid
 if(lid===next)return
 changeCase(true,next)
}
function readCase(){
 reader($('readings'),cam.position.z>ctl.target.z)
 $('inscriptions').showModal();$('inscriptions').scrollTop=0
}
$('read').onclick=readCase
$('closeRead').onclick=()=>$('inscriptions').close()
$('drive').onclick=()=>view(mode==='drive'?'front':'drive')
function move(){
 const w=solve(t)
 $('turns').textContent=$('guideTurns').textContent=(w.moon/tau).toFixed(3)+' turns'
 if(mode==='lunar'&&!isolated){
   const delta=new T.Vector3(28*(cos(w.carrier)-cos(carrierFocus)),28*(sin(w.carrier)-sin(carrierFocus)),0)
   cam.position.add(delta);ctl.target.add(delta);carrierFocus=w.carrier
 }
 for(let a of entries){
  let m=model[a.id],{x,y,z,axis:s}=a,b=w[s]||0
  if(['K','J','carrier'].includes(s)&&x>0){
   let d=s==='J'?52.0625:50;x=d*cos(w.carrier);y=-40+d*sin(w.carrier)
   if(a.id==='Kpin'){x+=18*cos(w.K);y+=18*sin(w.K)}
  }
  if(s==='phase'){x=-40*sin(w.moon);y=40*cos(w.moon)}
  if(s.startsWith('cursor')){
   let k=s.at(-1);b=w[k];let r=81+31*frac(-b/tau/(k==='N'?5:4));x-=r*sin(b);y+=r*cos(b)-81
  }
  m.rotation.z=b;m.position.set(x,y,z+sep*4.6*(z+a.h/2-42))
 }
 let u=frac((w.moon-w.year)/tau),l=t*235/19,cell=Math.floor((l+1e-8)%223)+1,n=Math.floor((l+1e-8)%235),yr=months[n]
 const deg=a=>(frac(a/tau)*360).toFixed(1)+'°'
 $('values').innerHTML=[['Mean Sun',deg(w.year)],['Moon',deg(w.moon)],['Lunar correction',(w.d*360/tau).toFixed(2)+'°'],['Illumination',Math.round(50-50*cos(tau*u))+'%'],['Metonic cell',n+1+' / 235'],['Saros cell',cell+' / 223'],['Games year',Math.floor((t+1e-8)%4)+1+' / 4'],['Exeligmos','+'+(Math.floor(((l+1e-8)/223)%3)*8)+' h'],['Callippic cycle',Math.floor((t/19+1e-8)%4)+1+' / 4']].map(([k,v])=>'<div class=line>'+k+'<b>'+v+'</b></div>').join('')
 $('month').textContent='Year '+yr[0]+'   ·   '+yr[1]+(yr[1].endsWith(' II')?(yr[0]===11?' (attested)':' (proposed)'):'')+'   ·   Node trial '+deg(-w.T)
 let e=D.ep[cell];$('eclipse').textContent=e?'Possibility • '+[...e].map(a=>({L:'lunar',S:'solar',l:'lunar (restored)',s:'solar (restored)','?':'solar uncertain'})[a]).join(' + '):'No eclipse entry in this cell'
 $('time').value=t;$('year').textContent=t.toFixed(3)+' y'
 const c=$('phase').getContext('2d');c.fillStyle='#0a151a';c.fillRect(0,0,88,88);c.fillStyle='#efd5a6'
 for(let y=-44;y<=44;y++){let x=Math.sqrt(44**2-y**2);c.fillRect(44+(u<.5?x*cos(tau*u):-x),y+44,x*(1-cos(tau*u)),1)}
}
function set(y){t=Math.min(76,Math.max(0,y));move();dirty=true}
// The physical shaft follows the true lunar angle. Invert this monotone
// relationship to get elapsed years even while the pin changes the speed.
function driveTo(a){
 let lo=0,hi=76
 if(a<=0)return set(0)
 if(a>=solve(76).moon)return set(76)
 for(let j=0;j<48;j++){
  const mid=(lo+hi)/2
  if(solve(mid).moon<a)lo=mid;else hi=mid
 }
 set((lo+hi)/2)
}
function stop(){dirty=true;on=false;turning=null;$('play').textContent='▶ Play';$('turn').textContent='↻ 1 turn'}
function singleTurn(){
 if(turning){stop();return}
 stop()
 if(lid==='closed')changeCase(true,'open')
 if(!model.Input.visible||isolated||mode==='explode')view('front')
 if(t>=76-1e-9)set(0)
 const a=solve(t).moon
 turning={a,start:performance.now(),to:Math.min(a+tau,solve(76).moon)}
 $('turn').textContent='Ⅱ Stop'
}
$('turn').onclick=singleTurn
document.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>view(b.dataset.v))
$('part').onchange=()=>{
 const id=$('part').value
 if(id==='Input'){view('drive');return}
 if(cased&&(!model[id].visible||!['hand','dial','slider'].includes(parts[id].role)||lid==='closed'))changeCase(false)
 selection=id
 if(!model[id].visible){isolated=false;mark();$('solo').click()}else{mark();show()}
}
$('frame').onclick=()=>{frame=!frame;isolated=false;show()}
$('faces').onclick=()=>{faces=!faces;isolated=false;show()}
function fit(){
 // Orthographic fit at the current orientation. Use geometry for visible
 // parts only so fitting still works in isolation and exploded views.
 cam.updateMatrixWorld()
 const box=new T.Box3(),inv=cam.matrixWorldInverse,tmp=new T.Matrix4()
 const include=m=>{
  if(!m.geometry)return
  if(!m.geometry.boundingBox)m.geometry.computeBoundingBox()
  box.union(m.geometry.boundingBox.clone().applyMatrix4(tmp.multiplyMatrices(inv,m.matrixWorld)))
 }
 scene.updateMatrixWorld(true)
 for(const m of Object.values(model))if(m.visible)include(m)
 if(cased)enclosure.root.traverseVisible(include)
 if(box.isEmpty())return
 let center=box.getCenter(new T.Vector3()).applyMatrix4(cam.matrixWorld),d=box.getSize(new T.Vector3())
 const offset=cam.position.clone().sub(ctl.target)
 ctl.target.copy(center);cam.position.copy(center).add(offset)
 span=Math.max(20,d.y*1.22);wide=Math.max(20,d.x*1.13);cam.zoom=1;ctl.update();resize()
}
$('solo').onclick=()=>{isolated=!isolated;show();if(isolated)fit();else view(mode)}
$('ring').onchange=()=>{scale=+$('ring').value;view('front');selection='scale'+scale;mark()}
$('zoomIn').onclick=()=>{cam.zoom=Math.min(26,cam.zoom*1.32);cam.updateProjectionMatrix()}
$('zoomOut').onclick=()=>{cam.zoom=Math.max(.22,cam.zoom/1.32);cam.updateProjectionMatrix()}
$('resetView').onclick=()=>{if(mode==='drive'&&!isolated)view('front');else fit()}
$('time').oninput=e=>{stop();set(+e.target.value)}
$('zero').onclick=()=>{stop();set(0)}
$('sep').oninput=e=>{const value=e.target.value;if(cased)view('explode');$('sep').value=value;sep=value/100;$('dist').textContent=value+'%';move()}
$('play').onclick=()=>{
 if(on){stop();return}
 stop()
 if(lid==='closed')changeCase(true,'open')
 if(t>=76&&+$('speed').value>0)set(0)
 if(t===0&&+$('speed').value<0)set(76)
 on=true;$('play').textContent='Ⅱ Pause'
}
for(const [id,step] of [['back',-19/235],['next',19/235],['more',1]])$(id).onclick=()=>{stop();set(t+step)}
const surface=render.domElement
let prev
function knobCenter(){
 const a=new T.Vector3(0,0,-34).project(cam)
 return [(a.x+1)*space.clientWidth/2,(1-a.y)*space.clientHeight/2,11*cam.zoom*space.clientHeight/(2*cam.top)]
}
function canTurn(){
 return model.Input.visible&&sep===0&&!isolated&&lid!=='closed'&&cam.position.z-ctl.target.z<-360
}
function knobGuide(){
 const [x,y,r]=knobCenter(),ok=canTurn()
 const k=$('labelknob')
 const gap=mode==='drive'?24:Math.min(r*11+12,space.clientWidth-x-r-112)
 k.style.setProperty('--lead',gap+'px')
 k.hidden=!ok||mode!=='drive'||!!grip||on||!!turning||lid==='beside'||gap<18||x+r+gap+96>space.clientWidth||y<45||x<0||y>space.clientHeight-60
 k.style.left=(x+r+gap)+'px';k.style.top=y+'px'
 space.classList.toggle('manual',ok&&mode==='drive')
}
function polar(e){
 const rect=surface.getBoundingClientRect(),ray=new T.Raycaster()
 ray.setFromCamera({x:(e.clientX-rect.left)*2/rect.width-1,y:1-(e.clientY-rect.top)*2/rect.height},cam)
 const q=ray.ray.intersectPlane(new T.Plane(new T.Vector3(0,0,1),34),new T.Vector3())
 if(!q)return null
 return {angle:atan2(-q.x,q.y),r:Math.hypot(q.x,q.y)}
}
surface.addEventListener('pointerdown',e=>{
 if(!canTurn()||e.button!==0||!e.isPrimary)return
 const p=polar(e)
 if(!p||p.r>11*Math.max(1,16/knobCenter()[2]))return
 e.stopImmediatePropagation();e.preventDefault();surface.setPointerCapture(e.pointerId)
 stop();prev=null;ctl.enabled=false
 grip={id:e.pointerId,a:p.r<1?null:p.angle,turned:false,x:e.clientX,y:e.clientY}
 surface.style.cursor='grabbing';dirty=true
},true)
surface.addEventListener('pointermove',e=>{
 if(!grip){
  if(e.buttons===0){let p=canTurn()?polar(e):null;surface.style.cursor=p&&p.r<11?'grab':''}
  return
 }
 if(grip.id!==e.pointerId)return
 const p=polar(e)
 if(!p||p.r<1){grip.a=null;return}
 if(grip.a!==null){
  const d=p.angle-grip.a
  driveTo(solve(t).moon+atan2(sin(d),cos(d)))
 }
 grip.a=p.angle
 if(Math.hypot(e.clientX-grip.x,e.clientY-grip.y)>3)grip.turned=true
},true)
function release(e){
 if(!grip||grip.id!==e.pointerId)return
 e.stopImmediatePropagation()
 const tap=!grip.turned&&e.type==='pointerup'
 grip=null;ctl.enabled=true;surface.style.cursor='';dirty=true
 if(tap){if(mode==='drive')singleTurn();else view('drive')}
}
for(const type of ['pointerup','pointercancel','lostpointercapture'])surface.addEventListener(type,release,true)
render.domElement.onpointerdown=e=>prev=[e.clientX,e.clientY]
render.domElement.onpointerup=e=>{
 if(!prev||Math.hypot(prev[0]-e.clientX,prev[1]-e.clientY)>4)return
 let b=space.getBoundingClientRect(),ray=new T.Raycaster();ray.setFromCamera({x:(e.clientX-b.left)/b.width*2-1,y:1-2*(e.clientY-b.top)/b.height},cam)
 let hit=ray.intersectObjects(Object.values(model).filter(m=>m.visible),false)[0]
 if(cased){
  const surface=ray.intersectObjects(enclosure.root.children.filter(g=>g.visible),true)[0]
  if(surface&&(!hit||surface.distance<hit.distance)){
   if(surface.object.parent!==enclosure.body||surface.object.material.transparent)readCase()
   return
  }
 }
 if(hit){selection=hit.object.name;mark();show()}
}
for(let k of Object.keys(D.images))$('images').add(new Option(k.replace('tiff','CT slice ').replace('raw','Raw projection '),k))
function gallery(n=0){
 const s=$('images');s.selectedIndex=(s.selectedIndex+s.length+n)%s.length;$('photo').src=D.images[s.value];$('photo').classList.remove('zoom')
 $('caption').textContent=s.value.startsWith('raw')?'Detector projection, square-root intensity display. Overlapping layers obscure individual tooth counts.':({tiff310:'The broken main rim shows teeth along the upper right arc. The bore and surviving arm directions constrain the main wheel. The exact tooth count remains open.',tiff355:'Several smaller wheels emerge behind the main wheel. Surviving outlines are incomplete and some edges merge into corrosion.',tiff425:'Part of the paired wheels survives near the right edge. The short arc gives several competing tooth counts.',tiff382:'The small wheel at upper right gives a peak of 32 teeth. The dark stripe across its hub is not used as evidence for the lunar pin and slot.'}[s.value]||'Reconstructed transverse section from the A6 AV TIFF stack. Consecutive slice spacing is 0.1 mm. Bright structures include metal, corrosion and imaging artifacts.')
}
$('evidence').onclick=()=>{$('images').value='tiff310';gallery();$('gallery').showModal()};$('photo').onclick=()=>$('photo').classList.toggle('zoom');$('images').onchange=()=>gallery();$('prevImg').onclick=()=>gallery(-1);$('nextImg').onclick=()=>gallery(1);$('close').onclick=()=>$('gallery').close()
let dirty=true;ctl.addEventListener('change',()=>dirty=true)
window.addEventListener('resize',()=>dirty=true)
for(let name of ['click','change','input','pointerup'])document.addEventListener(name,()=>dirty=true)
let last=performance.now()
function loop(now){
 if(turning){
  const u=Math.min(1,(now-turning.start)/2100)
  driveTo(turning.a+(turning.to-turning.a)*u*u*(3-2*u))
  if(u>=1)stop()
 }else if(on){
  set(t+Math.min(.1,(now-last)/1000)*+$('speed').value/365.25);if(t===0||t===76)stop()
 }
 last=now;ctl.update()
 if(on||dirty){
  if(cased&&(cam.position.z>ctl.target.z)!==backSide)orientCase()
  render.render(scene,cam);knobGuide();dirty=false
 }
 requestAnimationFrame(loop)
}
view(location.hash==='#drive'?'drive':'front');set(0)
// The shared #case address opens the exposed face. Use #enclosed for the box.
if(location.hash==='#enclosed')changeCase(true)
window.addEventListener('hashchange',()=>{
 cased=location.hash==='#enclosed';lid='open'
 view(location.hash==='#drive'?'drive':'front');dirty=true
})
const shareButton=$('share')
const shareURL=document.querySelector('meta[property="og:url"]').content+'#case'
let resetShare
function shareStatus(message){
 clearTimeout(resetShare)
 $('shareStatus').textContent=message
 resetShare=setTimeout(()=>$('shareStatus').textContent='',3000)
}
shareButton.onclick=async()=>{
 if(navigator.share){
  try{await navigator.share({url:shareURL,title:document.title});return}
  catch(err){if(err.name==='AbortError')return}
 }
 try{await navigator.clipboard.writeText(shareURL);shareStatus('Model link copied')}
 catch{window.prompt('Copy the direct link to the 3D model',shareURL)}
}
$('status').remove();requestAnimationFrame(loop)
