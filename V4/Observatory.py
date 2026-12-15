# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["cadquery","numpy","trimesh"]
# ///
"""Run with uv run Observatory.py. Dimensions in mm. Layout study, not fabrication drawings."""
import cadquery as cq, numpy as np, json, math
from pathlib import Path

# Measure your instrument from the deck and the azimuth centre before using these.
DECK = 1100
TUBE, OD, REAR, OFFSET, PIVOT, BASE = 686,184,244,38,355,390
ELEVATION=24
F=TUBE-REAR
teal='204c50'; trim='427171'; dark='162f35'; ivory='e4e6de'; inside='bccbc5'
alu='98adac'; brass='e8a645'; ink='172633'; rubber='10191f'; blue='365265'
parts=[]
def add(name,shape,color):
    assert shape.isValid() and shape.Volume()>0, name
    parts.append((group,name,shape,color))
def box(name,x,y,z,a,b,c,color):
    add(name,cq.Solid.makeBox(a,b,c,(x-a/2,y-b/2,z-c/2)),color)
def cyl(name,x,y,z,r,h,color,axis=(0,0,1),bore=0):
    p=cq.Vector(x,y,z)-cq.Vector(*axis)*(h/2)
    s=cq.Solid.makeCylinder(r,h,p,axis)
    if bore: s=s.cut(cq.Solid.makeCylinder(bore,h,p,axis))
    add(name,s,color)
def panel(name,points,y,depth,color):
    loop=cq.Wire.makePolygon([(x,y-depth/2,z) for x,z in points],close=True)
    add(name,cq.Solid.extrudeLinear(loop,[],(0,depth,0)),color)
X=(1,0,0); Y=(0,1,0)
# Shell radii and the hinge height are relative to the telescope table.
H=170
T=0.8128
OPEN=90
def segment(name,s,r1,r2,a,b,y,depth,color):
    def point(r,angle):
        t=math.radians(angle)
        return (s*r*math.cos(t),y-depth/2,H+r*math.sin(t))
    Q=cq.Edge
    mid=(a+b)/2
    es=[Q.makeThreePointArc(point(r2,a),point(r2,mid),point(r2,b)),Q.makeLine(point(r2,b),point(r1,b))]
    if r1: es.append(Q.makeThreePointArc(point(r1,b),point(r1,mid),point(r1,a)))
    es.append(Q.makeLine(point(r1,a),point(r2,a)))
    add(name,cq.Solid.extrudeLinear(cq.Wire.assembleEdges(es),[],(0,depth,0)),color)
group='Stand'
floor=-100
B=math.degrees(math.asin((H-floor)/700))
W=math.sqrt(700**2-(H-floor)**2)
slab=cq.Solid.makeBox(2*W,1140,18,(-W,-570,floor-18))
add('Base pan',slab,teal)
for i in [-1,1]:
    box('Bearer',i*345,0,-164,74,1130,92,dark)
    box('Tie',0,i*500,-164,616,76,92,trim)
    box('Side bearer',i*490,0,-151,216,70,66,teal)
    box('Table bearer',0,90*i,-164,616,76,92,trim)
    segment('Fixed skirt',i,700,700+T,-B,0,0,1140,trim)
    segment('Lower seal carrier',i,701,712,-1.8,0,0,1140,dark)
    for j in [-1,1]:
        segment('Cheek',i,0,700,-B,0,564*j,12,teal)
        # Flat triangles fill the lower corners below the circular sectors.
        panel('Apron',[(0,floor),(i*W,floor),(0,H)],564*j,12,teal)

    box('Pivot support',0,i*549,35,102,18,270,trim)
    cyl('Trunnion',0,i*590,H,21,40,alu,Y)
timber='b28250'; cap='2f5356'
group='Sled'
def brace(name,a,b,t,w,col):
    u,v=cq.Vector(*a),cq.Vector(*b)
    tangent=(v-u).normalized()
    normal=cq.Vector(1,0,0) if a[0]==b[0] else cq.Vector(0,1,0)
    side=tangent.cross(normal)
    p=[u-side*t/2,u+side*t/2,v+side*t/2,v-side*t/2]
    add(name,cq.Solid.extrudeLinear(cq.Wire.makePolygon([k-normal*w/2 for k in p],close=True),[],normal*w),col)
for i in [-1,1]:
    box('Skid',i*535,0,-970,140,1370,89,timber)
    box('Cross sill',0,i*500,-881,1330,140,89,timber)
    for j in [-1,1]:
        x,y=345*i,500*j
        box('Leg',x,y,-523.25,89,89,606.5,teal)
        box('Bearing plate',x,y,-215,134,136,10,alu)
        for dy in [-56,56]:
            cyl('Seat bolt',x,y+dy,-224,8,8,brass)
        box('Shoe',x,y,-831.5,153,128,10,cap)
        box('Socket web',x-i*49.5,y,-749,10,86,155,cap)
        for z in (-790,-708):
            cyl('Post bolt',x-i*58.5,y,z,10,8,brass,X)
        box('Splice',x-i*48.5,y,-271,8,90,102,trim)
        for z in (-248,-300):
            cyl('Splice bolt',x-i*57,y,z,9,9,brass,X)
        box('Pad',i*535,j*500,-1080,270,270,40,dark)
        box('Pack',i*535,j*500,-1037.25,180,194,45.5,alu)
        # Tie connection envelopes only. No anchor capacity is assigned.
        lug=cq.Solid.makeBox(10,105,76,(i*670-5,j*500-52.5,-919))
        lug=lug.cut(cq.Solid.makeCylinder(14,10,(i*670-5,j*500,-881),X))
        add('Tie tab',lug,brass)
        for shift in [-36,36]:
            cyl('Tab bolt',i*680,j*500+shift,-881,8,10,ink,X)
        box('Seat clip',i*535,j*575,-895.5,108,10,60,cap)
        box('Seat clip',i*535,j*625,-920.5,108,90,10,cap)
        cyl('Seat bolt',i*535,j*584,-891,9,8,brass,Y)
        cyl('Seat bolt',i*535,j*625,-911.5,9,8,brass)
    # Outside faces keep stays clear of the winch and control cabinet.
    brace('Side stay',(i*405,-500,-775),(i*405,500,-283),59,31,trim)
    brace('End stay',(-345*i,i*442,-802),(345*i,i*442,-601),50,27,trim)
group='Stand'
cyl('Front axle',0,-620,H,21,20,alu,Y)
cyl('Retainer',0,-634,H,29,8,ink,Y)
cyl('Service cap',0,-642,H,16,8,brass,Y)
# Space for independent spring returns and rotary damping on the rear pivot.
for k in range(4):
    cyl('Return cartridge '+str(k+1),0,620+20*k,H,79,18,trim if k%2 else dark,Y)
cyl('Rear shroud',0,651,H,87,84,teal,Y,bore=82)
cyl('Cover plate',0,696,H,86,6,alu,Y)
cyl('Spindle',0,703,H,25,8,dark,Y)
# Crosshead, four pull lines and a single winch with power-to-engage coupling.
for side in [-1,1]:
    box('Rail bracket',side*125,-607,-199,20,92,26,dark)
    box('Rail bracket',side*125,-607,-403,20,92,26,dark)
    cyl('Guide rod',side*125,-602,-301,8,178,alu)
    box('Drive plate',side*180,-497,-504,32,106,108,trim)
    box('Tie to frame',side*180,-495,-330,32,45,240,teal)
cyl('Single gearmotor',-177,-602,-507,51,142,blue,X)
cyl('Release clutch',-78,-602,-507,46,56,brass,X)
cyl('Drive shaft',25,-602,-507,11,150,alu,X)
cyl('Take-up drum',0,-602,-507,25,58,teal,X,bore=11)
for xs in [-32,32]:cyl('Flange',xs,-602,-507,42,6,dark,X,bore=11)
cyl('Speed governor',132,-602,-507,44,70,trim,X)
group='Crosshead'
rail=cq.Solid.makeBox(280,52,28,(-140,-630,-278))
for s in [-1,1]:
    rail=rail.cut(cq.Solid.makeCylinder(9,30,(125*s,-602,-279)))
    for rad,y in [(40,-612),(80,-589)]:cyl('Ferrule',rad*s,y,-245,6,10,dark)
add('Crosshead',rail,brass)
group='Guard'
box('Drive cover',0,-664,-143,560,10,792,teal)
for s in [-1,1]:
    box('Cover return',s*275,-641,-142,10,36,790,trim)
    box('Mount tab',s*275,-580,-194,10,86,32,trim)
box('Upper drip rail',0,-658,256,560,26,6,trim)
box('Status strip',0,-671,-137,148,4,13,dark)
for x in [-52,-26,0]:cyl('Status lamp',x,-675,-137,4,4,brass,Y)
for j in range(4):box('Louvre',0,-677,-467+18*j,165,16,7,trim)
group='Stand'
cyl('Plinth',0,0,-72,180,56,trim,bore=153)
cyl('Table',0,0,-22,234,44,alu)
box('Cabinet',0,442,-338,422,196,256,inside)
box('Gasket',0,544,-338,426,8,260,dark)
box('Door',0,555,-338,422,14,256,ivory)
box('Catch',166,569,-338,14,14,48,teal)
for k in range(6): box('Hood',-105,571,-278-k*15,110,18,6,trim)
for s,side in [(-1,'West'),(1,'East')]:
    for kind,r,a,b,y in [('Inner',740,-4,45,578),('Outer',782,40,90,600)]:
        group=side+kind
        segment('Rolled skin',s,r,r+T,a,b,0,2*y+16,ivory if kind=='Outer' else inside)

        # Cut windows out of the end frames. Thin opaque facing closes the openings.
        for j in [-1,1]:
            segment('End face',s,50,r,a,b,j*(y+5.25),0.5,ivory)
            segment('Hub web',s,22,115,a,b,j*y,10,teal)
            segment('Outer arc',s,r-30,r,a,b,j*y,10,teal)
            for t in [a,(a+b)/2-1,b-2]:
                segment('Radial spar',s,115,r-30,t,t+2,j*y,10,trim)
            segment('End trim',s,r-25,r,a,b,j*(y+6.5),2,teal)
            segment('Edge batten',s,50,r-25,a,a+0.85,j*(y+6.5),2,trim)
            segment('Edge batten',s,50,r-25,b-0.85,b,j*(y+6.5),2,trim)
        radius,dy,travel=(80,-589,45) if kind=='Inner' else (40,-612,90)
        segment('Pitch sector',s,22,radius,0,travel,dy,6,brass)
        segment('Drive dog',s,24,37,max(0,a)+1,b-1,(dy+3-y-5)/2,-dy-3-y-5,trim)
        for y0 in (-385,0,385):
            segment('Curved rib',s,r-16,r,a+1.2,b-1.2,y0,10,trim)
        for t in [a,b-1.2]:
            segment('Seal carrier',s,r-15,r,t,t+1.2,0,2*y-10,dark)
        segment('Seam detail',s,r+T,r+4,b-1.3,b,0,2*y+16,teal)
        segment('Drip strip',s,r+T,r+4,a,a+0.7,0,2*y+16,trim)
group='Mount'
cyl('Azimuth foot',0,0,13,BASE/2,26,ink)
cyl('Azimuth ring',0,0,29,BASE/2-6,6,brass)
cyl('Azimuth table',0,0,46,BASE/2-3,28,rubber)
box('Arm',-124,0,(PIVOT+60)/2,52,157,PIVOT-60,ink)
cyl('Altitude drive',-124,0,PIVOT,79,52,ink,X)
cyl('Clutch',-161,0,PIVOT,51,22,trim,X)
cyl('Knob',-179,0,PIVOT,32,14,rubber,X)
cyl('Saddle',(-98+OFFSET-OD/2)/2,0,PIVOT,56,98+OFFSET-OD/2,dark,X)
group='Tube'
r=OD/2
cyl('Tube',0,0,(-REAR+144)/2,r,REAR+144,blue,bore=r-4)
cyl('Rear collar',0,0,-REAR+14,r+5,28,ink,bore=r)
cyl('Cell',0,0,-REAR+8,r-4,16,ink)
cyl('Primary proxy',0,0,-REAR+30,75,22,alu)
cyl('Truss collar',0,0,130,r+5,28,ink,bore=r)
cyl('Removable shroud',0,0,(F-36+144)/2,r-6,F-36-144,dark,bore=r-8)
for x in (-66,66):
    cyl('Rail',x,75,(144+F-36)/2,7,F-36-144,alu)
cyl('Aperture ring',0,0,F-18,r+6,36,ink,bore=r-9)
cyl('Ring accent',0,0,F-6,r+7,6,brass,bore=r+6)
cyl('Secondary',0,0,F-24,22,23,ink)
box('Spider',0,0,F-24,2,2*(r-9),3,ink)
cyl('Focuser',r+20,0,F-20,25,48,ink,X)
cyl('Adapter',r+54,0,F-20,18,20,alu,X)
cyl('Camera proxy',r+95,0,F-20,35,62,teal,X)
cyl('Camera rim',r+122,0,F-20,36,6,brass,X,bore=35)
box('Finder foot',0,100,F-18,22,10,30,ink)
box('Finder',0,116,F-12,30,22,76,rubber)
# Mass model uses solid volumes. No credit for balance until the bench test.
import csv
density={'Rolled skin':2700,'End face':2700,'Hub web':500,'Outer arc':500,'Radial spar':500,'End trim':1100,'Edge batten':1100,'Pitch sector':2700,'Drive dog':2700,'Curved rib':500,'Seal carrier':500,'Seam detail':1100,'Drip strip':1100}
with open('Mass.csv','w') as out:
    writer=csv.writer(out)
    writer.writerow(['leaf','part','density kg per m3','mass kg','centroid x mm','centroid z relative to pivot mm'])
    for g,n,sh,c in parts:
        if g.startswith('East'):
            writer.writerow([g,n,density[n],round(sh.Volume()*density[n]*1e-9,6),round(sh.Center().x,4),round(sh.Center().z-H,4)])
print('Parts',len(parts),flush=True)
def pull(angle):
    return math.radians(angle)*40
def cables(angle):
    bottom=-240-pull(angle)
    for s in [-1,1]:
        for r,y in [(40,-612),(80,-589)]:
            yield 'Panel line',cq.Solid.makeCylinder(1.6,H-bottom,(s*r,y,bottom))
    yield 'Winch line',cq.Solid.makeCylinder(2.2,-278-pull(angle)+507,(0,-627,-507))

def pose(g,sh,angle):
    if g.startswith(('West','East')):
        s=1 if g.startswith('East') else -1
        return sh.rotate((0,0,H),(0,1,H),s*(angle if g.endswith('Outer') else angle/2))
    if g=='Crosshead':return sh.translate((0,0,-pull(angle)))
    if g=='Tube': return sh.rotate((0,0,0),X,90-ELEVATION).translate((OFFSET,0,PIVOT))
    return sh
for label,angle in [('Open',OPEN),('Closed',0),('Sled',0),('Pod',0)]:
    assembly=cq.Assembly(name='Observatory')
    chosen=[p for p in parts if (label=='Sled' and p[0]=='Sled') or (label=='Pod' and p[0] not in ['Sled','Tube','Mount']) or label in ('Open','Closed')]
    for g in dict.fromkeys(p[0] for p in chosen):
        unit=cq.Assembly(name=g)
        for idx,(gr,n,sh,c) in enumerate(parts):
            if g!=gr: continue
            unit.add(pose(gr,sh,angle),name=f'{n} {idx}',color=cq.Color(*[int(c[i:i+2],16)/255 for i in (0,2,4)]))
        assembly.add(unit)
    lines=list(cables(angle)) if label!='Sled' else []
    for idx,(n,sh) in enumerate(lines):assembly.add(sh,name=n+str(idx),color=cq.Color(.84,.44,.09))
    assembly.export(label+'.step')
    bounds=assembly.toCompound().BoundingBox()
    print(label,*(round(v,2) for v in [bounds.xlen,bounds.ylen,bounds.zlen]))
    check=cq.importers.importStep(label+'.step')
    assert len(check.solids().vals())==len(chosen)+len(lines) and all(x.isValid() for x in check.solids().vals())
    print('Reimport OK',len(check.solids().vals()),flush=True)
with open('Volumes.csv','w') as file:
    writer=csv.writer(file)
    writer.writerow(['Module','Component','CAD volume mm3'])
    for g,n,sh,c in parts:
        writer.writerow([g,n,round(sh.Volume(),1)])
data=[]; clouds={}
for g,n,sh,c in parts:
    v,f=sh.tessellate(0.4,0.18)
    v=np.array([v.toTuple() for v in v])
    clouds.setdefault(g,[]).append(v)
    data.append([g,n,c,v.round(3).flatten().tolist(),np.array(f).flatten().tolist()])
clouds={k:np.vstack(v) for k,v in clouds.items()}
rho=np.linalg.norm(clouds['Tube'],axis=1).max()+1
radius=rho+abs(OFFSET)
# Bound all azimuths and elevations by a sphere translated from the optical axis.
radial=rho+math.hypot(OFFSET,PIVOT-H)
assert radius<573 and radial<724
print('Moving panel radial and end clearances',724-radial,573-radius)
# Enclose every triangle by either the radial or axial strip occupied by its part.
maxZ=-1e6; minZ=1e6; width=0; minimum=1e6
for g in ('EastOuter','EastInner','WestOuter','WestInner'):
    s=1 if g.startswith('East') else -1
    x,y,z=clouds[g].T
    for theta in np.linspace(0,90,361):
        a=math.radians(theta if g.endswith('Outer') else theta/2)
        xx=s*x*math.cos(a)+(z-H)*math.sin(a)
        zz=-s*x*math.sin(a)+(z-H)*math.cos(a)+H
        assert xx.min()>-.001
        width=max(width,2*xx.max());minZ=min(minZ,zz.min())
        if theta==90:maxZ=max(maxZ,zz.max())
    for gr,n,c,v,f in data:
        if gr!=g: continue
        vs=np.array(v).reshape(-1,3)
        if abs(vs[:,1]).min() >=572.99: continue
        # Circular sections and rails have exact constant minimum radii.
        r0=np.hypot(vs[:,0],vs[:,2]-H).min()
        assert r0>723.99
        minimum=min(minimum,r0-radial)
print('Swing span, ground gap, top of open leaves',width,DECK+minZ,maxZ)
print('Open aperture vertical margin',PIVOT-75-max(maxZ,clouds['Stand'][:,2].max(),clouds['Guard'][:,2].max()))
Path('Geometry.json').write_text(json.dumps(dict(parts=data,axis=H,pivot=PIVOT,offset=OFFSET,angle=OPEN,el=ELEVATION,deck=DECK),separators=(',',':')))

# Check representative solid intersections on one symmetric side, including the guard and crosshead.
if __name__=='__main__':
    for theta in (90,75,60,45,30,15,0):
        def assembly_at(g):
            return cq.Compound.makeCompound([pose(k,sh,theta) for k,n,sh,c in parts if k==g])
        east=assembly_at('EastInner')
        top=assembly_at('EastOuter')
        fixed=cq.Compound.makeCompound([assembly_at(k) for k in ['Stand','Guard','Crosshead','Sled']])
        for x,y in [(east,top),(east,fixed),(top,fixed)]:
            v=x.intersect(y).Volume()
            if abs(v)>0.01:
                for u in x.Solids():
                    for w in y.Solids():
                        if u.intersect(w).Volume()>0.001: print('Overlap',u.Center(),w.Center(),flush=True)
                raise ValueError((theta,v))
        print('Solid intersection checks passed',theta,flush=True)
