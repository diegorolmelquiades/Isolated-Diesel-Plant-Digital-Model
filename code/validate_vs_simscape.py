from dynamics import *
# AP2 Simscape configuration: Pref = 0.75 fixed, PID clamp +-0.3, Kp=2, Ki=0.5
sims = {'C5': dict(S=20.12, Pm0=0.621859, dP=1.75, tab={0.5:(53.62,5.12,np.inf),1.0:(56.69,2.58,4.10),1.2:(56.94,2.17,4.54),1.5:(57.20,1.75,5.13)}),
        'C6': dict(S=18.108, Pm0=0.691459, dP=1.435, tab={0.5:(55.0,4.83,6.8),1.0:(57.1,2.42,3.7),1.2:(57.4,2.01,4.3),1.5:(57.6,1.61,5.0)})}
for c,d in sims.items():
    for H,(nad,roc,tr) in d['tab'].items():
        t,f,pm = simulate(H,2,0.5,d['Pm0'],d['dP']/d['S'],Pref=0.75)
        m = metrics(t,f)
        print(c,H,'ROM nadir %.2f (sim %.2f) RoCoF %.2f (%.2f) trec %.2f (%.2f) pre %.3f'%(m['nadir'],nad,m['rocof'],roc,m['trec'],tr,m['pre_dev']))
