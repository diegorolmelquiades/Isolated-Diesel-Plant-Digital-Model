import json, numpy as np
from dynamics import simulate, simulate_vec
ev=json.load(open('corrected_events.json'))['events']; Hs=np.round(np.arange(0.5,1.51,0.1),2)
def itae(H,kp,ki,Td=0.028,c='C5'):
    d=ev[c]; t,f,_=simulate(H,kp,ki,d['Pm0'],d['dP'],Pmax=0.88,Td=Td,dt=1e-3,t_end=20)
    m=t>=1; return np.trapezoid((t[m]-1)*abs(f[m]-60),t[m])
res={}
for name,KP,KI in [('map grid',np.arange(1,8.01,0.5),np.arange(0.25,3.01,0.25)),('wide grid',np.arange(1,12.01,0.5),np.arange(0.25,6.01,0.25))]:
    best=min(((itae(1.2,kp,ki),kp,ki) for kp in KP for ki in KI))
    rob=[]
    for Td in [0.0,0.025,0.05,0.075]:
        ok=np.ones(len(Hs),bool); wn=99; wt=0
        for c,d in ev.items():
            n,tr,_=simulate_vec(Hs,best[1],best[2],d['Pm0'],d['dP'],Td=Td); ok&=(n>=54)&(tr<=5); wn=min(wn,n.min()); wt=max(wt,tr.max())
        rob.append(dict(Td=Td,Hok=[float(h) for h,o in zip(Hs,ok) if o],wn=float(wn),wt=float(wt)))
    res[name]=dict(J=best[0],kp=best[1],ki=best[2],rob=rob); print(name,best,rob)
res['J_prop']=itae(1.2,5,1.25); res['J_trial']=itae(1.2,2,0.5); print(res['J_prop'],res['J_trial'])
json.dump(res,open('itae_benchmark.json','w'),indent=1,default=float)
