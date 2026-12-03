import json, numpy as np
from dynamics import *
import steady_state as ss   # reuse load flow (runs module once)
LF = ss.loadflow_capY
pre5 = LF(12.0, 0.0, 2.0)['Pg']; post5 = LF(12.0, 2.0, 2.0)['Pg']
S10, S9 = 20.12, 18.108
ev = {'C5': dict(Pm0=pre5/S10, dP=(post5-pre5)/S10, S=S10, desc='2 MW constant-power festival step, 10 blocks, bank on before event'),
      'C6': dict(Pm0=0.9*post5/S9, dP=0.1*post5/S9, S=S9, desc='trip of one loaded block at 14 MW peak, 10->9 blocks')}
print({k:(round(v['Pm0'],4), round(v['dP'],4), round(v['dP']*v['S'],3)) for k,v in ev.items()}, pre5, post5)
res = {'events': ev, 'heuristic': {}, 'conv': {}}
for c,d in ev.items():
    for H in [0.5,0.75,1.0,1.2,1.5]:
        t,f,pm = simulate(H,2,0.5,d['Pm0'],d['dP'],Pmax=0.88)
        m = metrics(t,f); res['heuristic'][f'{c}_{H}'] = m
        print(c,H,{k:round(float(v),3) for k,v in m.items()}, 'G2' if g2(m) else '--')
# convergence (step halving) at H = 1.2 and 0.5
for c,d in ev.items():
    for H in [0.5,1.2]:
        r=[]
        for dt in [1e-3,5e-4,2.5e-4,1.25e-4]:
            t,f,pm = simulate(H,2,0.5,d['Pm0'],d['dP'],Pmax=0.88,dt=dt); r.append(metrics(t,f))
        res['conv'][f'{c}_{H}'] = [(x['nadir'],x['trec']) for x in r]
        print('conv',c,H,[(round(x['nadir'],4),round(x['trec'],3)) for x in r])
json.dump(res, open('corrected_events.json','w'), indent=1, default=lambda o: float(o) if np.isfinite(o) else 'inf')
