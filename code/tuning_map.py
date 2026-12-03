"""Joint G2 compliance map over (H, Td, Kp, Ki) for both corrected events and robust tuning selection."""
import json, numpy as np, time
from dynamics import simulate_vec
ev = json.load(open('corrected_events.json'))['events']
Hs = np.round(np.arange(0.5,1.51,0.1),2); Kps = np.arange(1,8.01,0.5); Kis = np.arange(0.25,3.01,0.25); Tds=[0.0,0.025,0.05]
HH,KK,II = np.meshgrid(Hs,Kps,Kis, indexing='ij')
R = {}
for Td in Tds:
    for c,d in ev.items():
        nad,tr,rc = simulate_vec(HH,KK,II,d['Pm0'],d['dP'],Td=Td)
        R[(c,Td)] = (nad,tr)
ok = {Td: np.ones(HH.shape,bool) for Td in Tds}
for (c,Td),(n,t) in R.items(): ok[Td] &= (n>=54)&(t<=5)
okall = np.all([ok[Td] for Td in Tds],axis=0)
robust = okall.all(axis=0)
nm = np.min([ (R[(c,Td)][0]-54)/6 for c in ev for Td in Tds],axis=0).min(axis=0)
tm = np.min([ (5-R[(c,Td)][1])/5 for c in ev for Td in Tds],axis=0).min(axis=0)
score = np.where(robust, np.minimum(nm,tm), -1)
i,j = np.unravel_index(np.argmax(score), score.shape)
print('robust pairs', robust.sum(), 'best Kp %.2f Ki %.2f nad %.3f trec %.3f'%(Kps[i],Kis[j],nm[i,j],tm[i,j]))
for q in np.argsort(score.ravel())[::-1][:10]:
    a,b=np.unravel_index(q,score.shape); print(' ',Kps[a],Kis[b],round(nm[a,b],3),round(tm[a,b],3))
ih=list(Kps).index(2.0); jh=list(Kis).index(0.5)
for Td in Tds: print('heuristic Td',Td, ok[Td][:,ih,jh].astype(int))
np.savez('tuning_map.npz', Hs=Hs,Kps=Kps,Kis=Kis,Tds=Tds, **{f'ok{int(round(Td*1000))}':ok[Td] for Td in Tds}, okall=okall, score=score, nm=nm, tm=tm,
         **{f'{c}_{int(round(Td*1000))}_n':R[(c,Td)][0] for (c,Td) in R}, **{f'{c}_{int(round(Td*1000))}_t':R[(c,Td)][1] for (c,Td) in R})
