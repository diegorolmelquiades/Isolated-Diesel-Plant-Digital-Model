import json
from dynamics import *
ev=json.load(open('corrected_events.json'))['events']
rows=[]
for c,d in ev.items():
  for (kp,ki) in [(2,0.5),(5,1.25)]:
    for Td in [0,0.05]:
      for H in [0.5,1.0,1.5]:
        t,f,pm=simulate(H,kp,ki,d['Pm0'],d['dP'],Pmax=0.88,Td=Td,dt=5e-4); m=metrics(t,f)
        rows.append((c,kp,ki,Td,H,float(round(m["nadir"],2)),round(m['rocof'],2),round(m['trec'],2),bool(g2(m)),round(pm.max(),3)))
        print(rows[-1])
json.dump(rows,open('table_events.json','w'))
