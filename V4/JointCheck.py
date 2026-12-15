"""Check the proposed vertical split, using conservative swept boxes on any axis."""
import cadquery as cq
def solids(name):
    return [(s,s.BoundingBox()) for s in cq.importers.importStep(name+'.step').solids().vals()]
def xy(a,b):
    return min(a.xmax,b.xmax)-max(a.xmin,b.xmin)>.001 and min(a.ymax,b.ymax)-max(a.ymin,b.ymin)>.001
def z(a,b):
    return min(a.zmax,b.zmax)-max(a.zmin,b.zmin)>.001
base,head=solids('Sled'),solids('Pod')
pairs=[(s,t) for s,a in base for t,b in head if xy(a,b) and a.zmax>b.zmin+.001]
print('Potential vertical split conflicts',len(pairs))
assert not pairs
for s,t in pairs:
    print('Check',s.Center(),t.Center())
for i,(s,a) in enumerate(base):
    for j,(t,b) in enumerate(base[:i]):
        if xy(a,b) and z(a,b) and s.intersect(t).Volume()>.01:
            raise ValueError(('Base overlap',i,j,s.Center(),t.Center()))

print('Lower assembly pairwise volume check passed')
