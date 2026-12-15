"""Transport study, CAD takeoff plus named allowances. Excludes detachable optics and anchors."""
import csv, collections
with open('Volumes.csv') as f: rows=list(csv.reader(f))[1:]
with open('Mass.csv') as f: moving=2*sum(float(r[3]) for r in list(csv.reader(f))[1:])
weights=collections.defaultdict(float)
def volume(prefix,names,dens):
    for group,n,mm in rows:
        if group==prefix and n in names.split('|'):
            weights['Base' if prefix=='Sled' else 'Pod',n,f'{dens} kg/m3']+=float(mm)*1e-9*dens
volume('Sled','Skid|Cross sill|Leg|End stay|Side stay',600)
volume('Sled','Bearing plate|Shoe|Socket web|Splice|Seat clip|Tie tab|Tab bolt|Splice bolt|Seat bolt|Post bolt',7850)
volume('Sled','Pad|Pack',900)
volume('Stand','Base pan|Cheek|Apron|Table|Plinth|Pivot support',550)
volume('Stand','Bearer|Side bearer|Tie|Table bearer',550)
volume('Stand','Fixed skirt',2700)
weights['Pod','Four moving panels','V3 CAD masses']=moving
for group,name,kg in [
('Base','Unmodelled fasteners and restraints',4),
('Pod','Drive, clutch, lines and guides',12),
('Pod','Return units, bearings and housings',10),
('Pod','Weather cover, consumables, seals and hardware',7),
('Pod','Controls, charger and backup pack',10)]:
    weights[group,name,'Allowance']=kg
with open('Moving.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['Section','Item','Estimate basis','kg'])
    for k,v in weights.items():w.writerow([*k,round(v,2)])
    for section in ('Base','Pod'):
        kg=sum(v for k,v in weights.items() if k[0]==section)
        print(section,round(kg,1),'kg');w.writerow([section,'Subtotal','',round(kg,1)])
print('Estimated total',round(sum(weights.values()),1),'kg')
with open('V3-costs.csv') as f:
    old=[r for r in list(csv.reader(f))[1:] if r[0]!='Totals' and 'independent pier' not in r[1]]
assert len(old)==17
with open('Budget.csv','w') as f:
    w=csv.writer(f);w.writerow(['Group','Scope','Donor CAD','Planning CAD','Notes'])
    items=[(r[0],r[1],float(r[5]),float(r[6]),r[7]) for r in old]+[
        ('Support','Treated runners, cross sills, posts and braces',95,180,'Stock allowance. Includes shared table support.'),
        ('Support','Base hardware and removable joints',70,155,'Brackets, corrosion protection and fasteners.'),
        ('Site','Reusable spreader pads and packing',50,120,'No cast concrete.'),
        ('Site','Gravel and site preparation',40,100,'Material allowance for a suitable site with good access.'),
        ('Site','Removable tie-down system',175,350,'Placeholder only. Requires site-specific selection and verification.')]
    w.writerows(items)
    for n in ['Support','Site','All']:
        sub=[sum(x[i] for x in items if n=='All' or x[0]==n) for i in [2,3]]
        w.writerow(['Totals',n+' before tax',*sub])
        totals=[round(v*1.356,2) for v in sub]
        print(n,sub,totals);w.writerow(['Totals',n+' with HST and 20% reserve',*totals])
