"""Additional analyses requested by the simulated review (v3):
M2 initial-condition sensitivity, M7 engine-lag Tm sensitivity, M5 ITAE benchmark tuning, M6 fuel-curve sensitivity."""
import json, numpy as np
from dynamics import simulate, metrics, g2, simulate_vec
ev = json.load(open('corrected_events.json'))['events']
out = {}
def run(c, H, kp, ki, Td=0.05, Pm0=None, Tm=1.0, dP=None):
    d = ev[c]; t,f,pm = simulate(H,kp,ki,d['Pm0'] if Pm0 is None else Pm0, d['dP'] if dP is None else dP,
                                 Pmax=0.88, Td=Td, Tm=Tm, dt=5e-4)
    return metrics(t,f)
# ---- M2: initial conditions as in EMT
rows=[]
for c,pms in [('C5',[ev['C5']['Pm0'],0.6207]),('C6',[ev['C6']['Pm0'],0.7188,0.7351])]:
    for H in [0.5,1.0,1.5]:
        r=[run(c,H,5,1.25,Pm0=p) for p in pms]
        rows.append((c,H,[(round(m['nadir'],3),round(m['trec'],3)) for m in r]))
        print('M2',c,H,rows[-1][2])
out['M2']=rows
# ---- M7: Tm sensitivity -> compliant H range
Hs=np.round(np.arange(0.5,1.51,0.1),2)
res={}
for kp,ki in [(2,0.5),(5,1.25)]:
    for Tm in [0.35,0.5,0.75,1.0]:
        for Td in [0.0,0.05]:
            ok=np.ones(len(Hs),bool); wt=0; wn=99
            for c,d in ev.items():
                n,tr,_=simulate_vec(Hs,kp,ki,d['Pm0'],d['dP'],Td=Td,Tm=Tm)
                ok&=(n>=54)&(tr<=5); wt=max(wt,tr.max()); wn=min(wn,n.min())
            res[f'{kp},{ki},{Tm},{Td}']=dict(ok=ok.astype(int).tolist(), worst_trec=float(wt), worst_nadir=float(wn))
            print('M7',kp,ki,'Tm',Tm,'Td',Td,ok.astype(int),'worst n %.2f t %.2f'%(wn,wt))
out['M7']=res
# ---- M5: ITAE-optimal tuning at nominal H = 1.2 s, Td = 28 ms, festival step
def itae(H,kp,ki,Td=0.028,c='C5'):
    d=ev[c]; t,f,_=simulate(H,kp,ki,d['Pm0'],d['dP'],Pmax=0.88,Td=Td,dt=1e-3,t_end=20)
    m=t>=1; return np.trapezoid((t[m]-1)*abs(f[m]-60),t[m])
best=None
for kp in np.arange(1,12.01,0.5):
    for ki in np.arange(0.25,6.01,0.25):
        J=itae(1.2,kp,ki)
        if best is None or J<best[0]: best=(J,kp,ki)
print('ITAE best',best, 'ITAE proposed', itae(1.2,5,1.25), 'ITAE trial', itae(1.2,2,0.5))
kp_i,ki_i=best[1],best[2]
rob=[]
for Td in [0.0,0.025,0.05,0.075]:
    ok=np.ones(len(Hs),bool); wn=99; wt=0
    for c,d in ev.items():
        n,tr,_=simulate_vec(Hs,kp_i,ki_i,d['Pm0'],d['dP'],Td=Td)
        ok&=(n>=54)&(tr<=5); wn=min(wn,n.min()); wt=max(wt,tr.max())
    rob.append(dict(Td=Td,ok=ok.astype(int).tolist(),wn=float(wn),wt=float(wt)))
    print('ITAE pair robustness Td',Td,ok.astype(int),'worst n %.2f t %.2f'%(wn,wt))
out['M5']=dict(best=best,itae_prop=itae(1.2,5,1.25),itae_trial=itae(1.2,2,0.5),rob=rob)
json.dump(out,open('extra_analyses.json','w'),indent=1,default=float)
