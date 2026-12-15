import * as T from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
const q=id=>document.getElementById(id), d=JSON.parse(q('shapes').textContent), el=q('view');
const canvas=q("canvas");
const gl=canvas.getContext("webgl2",{alpha:true,antialias:true,preserveDrawingBuffer:true});
if(gl) {
const r=new T.WebGLRenderer({canvas,context:gl,antialias:true,alpha:true});
r.setPixelRatio(Math.min(2.5,window.devicePixelRatio*1.5));
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
const scene=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,10,18000);
cam.up.set(0,0,1);
const orbit=new OrbitControls(cam,canvas);
orbit.enablePan=false;orbit.minZoom=.55;orbit.maxZoom=5;orbit.maxPolarAngle=1.81;
const sky=new T.HemisphereLight(0xfffdf6,0xd4e5f5,1.93);sky.position.set(0,0,4000);scene.add(sky);
let sun=new T.DirectionalLight(0xfff5e9,2.04);
sun.position.set(2700,-3200,5300);sun.castShadow=true;
Object.assign(sun.shadow.camera,{left:-2450,right:2450,bottom:-2450,top:2450,near:10,far:12500});
sun.shadow.mapSize.set(2048,2048);sun.shadow.normalBias=3;sun.shadow.bias=-.00015;scene.add(sun);
let back=new T.DirectionalLight(0xe5f6fe,1.05);back.position.set(-700,2900,2200);scene.add(back);
let floor=new T.Mesh(new T.PlaneGeometry(14000,14000),new T.ShadowMaterial({opacity:.17}));floor.position.z=-d.deck-1;floor.receiveShadow=true;scene.add(floor);
const groups={};for(let k of ['WestInner','EastInner','WestOuter','EastOuter','Stand','Sled','Guard','Crosshead','Tube','Mount']){groups[k]=new T.Group();scene.add(groups[k]);}
const turret=new T.Group();scene.add(turret);turret.add(groups.Tube,groups.Mount);
groups.Tube.position.set(d.offset,0,d.pivot);
for(let [g,n,c,verts,faces] of d.parts){
  let geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(verts,3));geo.setIndex(faces);geo.computeVertexNormals();
  let side=g.startsWith('West')?-1:g.startsWith('East')?1:0;
  if(side){geo.translate(0,0,-d.axis);groups[g].position.z=d.axis;}
  let m=new T.Mesh(geo,new T.MeshStandardMaterial({color:'#'+c,roughness:.67,metalness:.14,side:T.DoubleSide}));
  m.castShadow=m.receiveShadow=true;m.name=n;groups[g].add(m);
  let lines=new T.LineSegments(new T.EdgesGeometry(geo,28),new T.LineBasicMaterial({color:0x0e3437,transparent:true,opacity:.29}));
  m.add(lines);
}
const lines=[];
for(const [x,y,top,base,rad] of [[40,-612,d.axis,-240,2.8],[-40,-612,d.axis,-240,2.8],[80,-589,d.axis,-240,2.8],[-80,-589,d.axis,-240,2.8],[0,-627,-278,-507,3.3]]){
 const m=new T.Mesh(new T.CylinderGeometry(rad,rad,1,10),new T.MeshBasicMaterial({color:0xe89930}));m.rotation.x=Math.PI/2;m.position.set(x,y,0);scene.add(m);lines.push({m,top,base});
}
const pod=new T.Group();scene.add(pod);
for(const key of ['Stand','WestInner','EastInner','WestOuter','EastOuter','Guard','Crosshead'])pod.add(groups[key]);
for(const item of lines)pod.add(item.m);
let amount=0, mode='split', anim=0;

const walls=[];for(const g of ['WestInner','EastInner','WestOuter','EastOuter','Stand','Sled','Guard','Crosshead'])groups[g].traverse(o=>{if(o.isMesh)walls.push(o)});
const axis=new T.Vector3(0,0,1),ray=new T.Raycaster();
const end=new T.Mesh(new T.SphereGeometry(14,16,10),new T.MeshBasicMaterial({color:0xd96b2c}));scene.add(end);
const line=new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(),new T.Vector3()]),new T.LineDashedMaterial({color:0xd96b2c,dashSize:33,gapSize:15}));
line.frustumCulled=false;scene.add(line);
function sight(){
 scene.updateMatrixWorld(true);
 const start=groups.Tube.localToWorld(new T.Vector3(0,0,0));
 const direction=axis.clone().transformDirection(groups.Tube.matrixWorld);
 ray.set(start,direction);
 const hit=ray.intersectObjects(walls,false)[0];
 const show=q('ray').checked;
 line.visible=show;end.visible=show&&!!hit;
 const finish=hit?hit.point:ray.ray.at(1700,new T.Vector3());
 end.position.copy(finish);
 line.geometry.attributes.position.setXYZ(0,...start.toArray()).setXYZ(1,...finish.toArray());
 line.geometry.attributes.position.needsUpdate=true;
 line.computeLineDistances();
 q('status').textContent=hit?'Blocked by '+hit.object.name.toLowerCase():'Centre clear';
}
function resize(){
 const w=el.clientWidth,h=el.clientHeight;r.setSize(w,h,false);
 const frame=mode==='split'?Math.max(3380,2620*h/w):mode==='base'?Math.max(1730,2350*h/w):Math.max(2740-270*amount,2650*h/w);
 cam.top=frame/2+-62-136*amount;cam.bottom=-frame/2+-62-136*amount;cam.right=frame*w/h/2;cam.left=-cam.right;cam.updateProjectionMatrix();draw()
}
function draw(){r.render(scene,cam)}
function home(){
 cam.position.set(4160,-6150,2990);cam.zoom=1;orbit.target.set(0,0,mode==="base"?-580:mode==="split"?300:20);orbit.update();resize()
}
function update(){
 for(const side of ['East','West']){
  const sense=side==='East'?1:-1;
  groups[side+'Outer'].rotation.y=sense*amount*d.angle*Math.PI/180;
  groups[side+'Inner'].rotation.y=sense*amount*d.angle/2*Math.PI/180;
 }
 const mm=40*amount*Math.PI/2;
 groups.Crosshead.position.z=-mm;
 for(const {m,top,base} of lines){let a=top<0?top-mm:top,b=top<0?base:base-mm;m.scale.y=a-b;m.position.z=(a+b)/2}
 pod.position.z=mode==='split'?Number(q('gap').value):0;
 q('distance').textContent=pod.position.z+' mm';
 q('outer').textContent=(amount*90).toFixed(1)+'°';q('inner').textContent=(amount*45).toFixed(1)+'°';
 q('travel').textContent=mm.toFixed(1)+' mm';q('extent').style.width=amount*100+'%';
 groups.Tube.rotation.x=(90-Number(q('alt').value))*Math.PI/180;
 turret.rotation.z=-Number(q('az').value)*Math.PI/180;
 q('bearing').textContent=q('az').value+'°';
 q('degree').textContent=q('alt').value+'°';
 q('swing').value=Math.round(amount*100);
 q('percent').textContent=Math.round(amount*100)+'%';
 sight();resize();
}
function choose(name){
 mode=name;
 for(let b of document.querySelectorAll('button[data-mode]')) b.setAttribute('aria-pressed',String(b.dataset.mode===name));

 const separate=['base','split'].includes(mode);
 pod.visible=mode!=='base';turret.visible=!separate;
 for(const id of ['controls','band'])q(id).hidden=separate;
 q('lift').hidden=mode!=='split';q('baseNotes').hidden=mode!=='base';
 if(separate)q('ray').checked=false;
 groups.Guard.visible=!['drive','cut'].includes(name);
 for(let b of ['WestInner','EastInner','WestOuter','EastOuter']){
  for(let m of groups[b].children)m.visible=name!=='cut'||!['Rolled skin','End face'].includes(m.name);
 }
 q('state').textContent='Motion study';
 q('msg').textContent=name==='drive'?'Cover hidden. Move Opening to see the shared crosshead pull both pairs. Cable wrap and joints are schematic.':name==='cut'?'Aluminium skins and drive cover hidden. Rib openings are covered during operation.':'Both pairs start together. The smaller cable sectors turn twice as far.';
}
function move(goal,ms=1100,done=()=>{}){
 cancelAnimationFrame(anim);let a=amount,t0=performance.now();
 function tick(t){let f=Math.min(1,Math.max(0,(t-t0)/ms));amount=a+(goal-a)*f*f*(3-2*f);update();if(f<1)anim=requestAnimationFrame(tick);else done()}
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)tick(t0+ms+1);else anim=requestAnimationFrame(tick);
}
function preset(name){
 cancelAnimationFrame(anim);choose(name);home();
 if(mode==='drive'){cam.position.set(540,-6850,260);orbit.target.set(0,0,-20);cam.zoom=1.62;orbit.update()}
 if(mode==='cut'){cam.position.set(3250,-6320,2450);cam.zoom=.97;orbit.update()}
 move(mode==='open'?1:['closed','split','base'].includes(mode)?0:mode==='drive'?.65:.34);
}
for(let b of document.querySelectorAll('button[data-mode]')) b.onclick=()=>preset(b.dataset.mode);
q('swing').oninput=e=>{cancelAnimationFrame(anim);amount=e.target.value/100;choose(['drive','cut'].includes(mode)?mode:amount===1?'open':amount===0?'closed':'');update()};
q('ray').onchange=q('alt').oninput=q('az').oninput=update;
q('gap').oninput=update;
q('home').onclick=()=>{q('alt').value=d.el;q('az').value=0;q('ray').checked=false;q('gap').value=690;preset('split')};
q('power').onclick=()=>{
 if(mode!=='drive'){choose('');home()}
 q('state').textContent='Simulated power loss';q('msg').textContent='Clutch released. Springs return the panels if the path is clear.';
 move(0,2400,()=>{q('state').textContent='Closed · simulated';q('msg').textContent='Reopening requires confirmed closure, healthy sensors, recovered power and a fresh request.';});
};
q('snow').onclick=()=>{
 choose('closed');home();move(0,700,()=>{q('state').textContent='Snow lockout · simulated';q('msg').textContent='Snow detected before a session. Opening stays inhibited until both sweep zones and the roof are clear.';});
};
orbit.addEventListener('change',draw);new ResizeObserver(resize).observe(el);
choose("split");home();update();q('static').hidden=true;canvas.hidden=false;
}else{for(const id of ['controls','top','band','lift'])q(id).hidden=true;q('tip').textContent='Open the local HTML file in a WebGL 2 browser to rotate the model.';}
