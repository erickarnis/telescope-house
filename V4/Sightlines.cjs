// Run from V4. Project each triangle onto a plane normal to the line of sight.
// A positive radius indicates the radius of a parallel beam around that line.
const fs=require("node:fs"), D=Math.PI/180;
function mesh(file,v2){
 let d=JSON.parse(fs.readFileSync(file)),tri=[];
 for(let [g,name,c,v,f] of d.parts){
  if(g==='Tube'||g==='Mount')continue;
  let side=g.startsWith("East")?1:g.startsWith("West")?-1:0;
  let t=side*(g.endsWith('Inner')?45:d.angle)*D,ox=v2?0:side*d.axis,oz=v2?d.axis:0;
  let pts=[];
  for(let i=0;i<v.length;i+=3){
   let x=v[i]-ox,z=v[i+2]-oz;
   pts.push([ox+x*Math.cos(t)+z*Math.sin(t),v[i+1],oz+z*Math.cos(t)-x*Math.sin(t)-d.pivot]);
  }
  for(let j=0;j<f.length;j+=3){
   let p=[pts[f[j]],pts[f[j+1]],pts[f[j+2]]];
   if(p.some(a=>a[2]>=-75))tri.push(p);
  }
 }
 return {tri,offset:d.offset}
}
function test({tri,offset},A,E){
 const ca=Math.cos(A*D),sa=Math.sin(A*D),ce=Math.cos(E*D),se=Math.sin(E*D);
 let gap=1e10;
 for(let vertices of tri){
   let p=vertices.map(([x,y,z])=>{let ahead=-x*sa-y*ca;return [x*ca-y*sa-offset,z*ce-ahead*se,ahead*ce+z*se]});
   if(p.every(a=>a[2]<=0))continue;
   let crosses=[];
   for(let i=0;i<3;i++){
     let [x,y,z]=p[i], [u,v,w]=p[(i+1)%3];
     crosses.push(x*v-y*u);
     let dx=u-x,dy=v-y, t=Math.max(0,Math.min(1,-(x*dx+y*dy)/(dx*dx+dy*dy||1)));
     if(z+(w-z)*t>0)gap=Math.min(gap,(x+t*dx)**2+(y+t*dy)**2);
   }
   if(crosses.every(x=>x>=0)||crosses.every(x=>x<=0)){
     let sum=crosses[0]+crosses[1]+crosses[2];
     if(Math.abs(sum)>1e-9&&(crosses[1]*p[0][2]+crosses[2]*p[1][2]+crosses[0]*p[2][2])/sum>0)return 2;
   }
 }
 return gap<1e-7?2:gap<=75*75?1:0;
}
let data=[mesh('Geometry.json',true)];
const step=.25,table=['version,elevation_deg,azimuth_step_deg,centre_blocked_count,partial_only_count,clear_count,total_count'];
for(let [i,m] of data.entries()){
 let total=0,clipped=0,blocked=0;
 for(let e=0;e<=90;e++){
  let a=[0,0,0];
  for(let j=0;j<360/step;j++)a[test(m,j*step,e)]++;
  let row=[4,e,step,a[2],a[1],a[0],360/step].join(',');
  table.push(row);
  if(e===0||a[1]+a[2])console.log(row);
  if(e<90){let weight=Math.sin((e+.5)*D)-Math.sin(Math.max(0,e-.5)*D);total+=weight;clipped+=weight*(a[1]+a[2])*step/360;blocked+=weight*a[2]*step/360;}
 }
 console.log('sky percent centre, any clipping',blocked*100, clipped*100);
}
fs.writeFileSync('Sightlines.csv',table.join('\n')+'\n');
