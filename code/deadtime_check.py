import json
from dynamics import *
ev = json.load(open('corrected_events.json'))['events']
for Kp,Ki in [(2,0.5),(3.5,1.0),(4,1.0),(4,1.25),(5,1.5)]:
    for Td in [0,0.05,0.1,0.15]:
        row=[]
        for c,d in ev.items():
            for H in [0.5,1.5]:
                t,f,pm=simulate(H,Kp,Ki,d['Pm0'],d['dP'],Pmax=0.88,Td=Td,dt=5e-4)
                m=metrics(t,f); row.append('%s H%.1f %.2f/%.2f%s'%(c,H,m['nadir'],m['trec'],'' if g2(m) else '*'))
        print(Kp,Ki,'Td',Td,' | '.join(row))
