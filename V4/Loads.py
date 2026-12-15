"""Static loads from the two east leaves. West is mirrored. SI units."""
import csv, math
with open('Mass.csv') as f:
    data = list(csv.reader(f))[1:]
def gravity(rows,angle):
    t=math.radians(angle)
    return sum(float(m)*9.81*(float(x)*math.cos(t)+float(z)*math.sin(t))/1000 for _,_,_,m,x,z in rows)
def mass(rows):
    return sum(float(row[3]) for row in rows)
leaves=[[row for row in data if row[0]=='East'+part] for part in ['Outer','Inner']]
print('Mass per leaf',*[round(mass(leaf),2) for leaf in leaves],'total one side',round(mass(data),2))
G=[[gravity(leaves[0],i/4),gravity(leaves[1],i/8)] for i in range(361)]
print('Peak gravity moment per leaf and per side',max(g[0] for g in G),max(g[1] for g in G),max(map(sum,G)))
print('Closed, mid and open moments',G[0],G[180],G[360])
# Ideal constant torques are a design study, not purchased spring ratings.
bias=[math.ceil(max(g[k] for g in G)*1.25) for k in [0,1]]
print('Assumed constant returns',bias)
def load(pair):
    return 2*(pair[0]/.04+pair[1]/.08)
with open('Loads.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['opening percent','yoke mm','outer deg','inner deg','outer gravity Nm','inner gravity Nm','unassisted closing N','ideal return surplus N','drum opening Nm'])
    forces=[]
    for i,g in enumerate(G):
        a=i/4;force=load(bias)-load(g);forces.append(force)
        w.writerow([round(x,4) for x in [100*a/90,40*math.radians(a),a,a/2,*g,load(g),force,force*.025]])
print('Unassisted peak N',max(map(load,G)),'Ideal bias surplus N',min(forces),max(forces),'Drum peak Nm',max(forces)*.025)
print('Ideal spring energy J',2*(bias[0]*math.pi/2+bias[1]*math.pi/4))
with open('V2-reference.csv') as f:
    v2=[[g,n,None,m,x,z] for g,n,m,x,z in list(csv.reader(f))[1:]]
upper=[r for r in v2 if r[0]=='EastOuter']
lower=[r for r in v2 if r[0]=='EastInner']
q2=max(gravity(upper,i/4)+gravity(lower,max(0,i/4-43)) for i in range(361))
print('Comparable whole V2 mass, moment',mass(v2),q2)
print('V3 reduction percent (mass, moment)',100*(1-mass(data)/mass(v2)),100*(1-max(map(sum,G))/q2))
