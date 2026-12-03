"""M6: sensitivity of the commitment savings to the shape of the specific-consumption curve.
All curves pass through the datasheet scale (0.2377 L/kWh at 75 %, 0.2352 at 100 %)."""
import json, numpy as np, steady_state as ss
bp=np.array([0.10,0.25,0.50,0.75,1.00])
curves={'base':0.84*np.array([0.50,0.38,0.30,0.283,0.28]),
        'flat':0.84*np.array([0.40,0.33,0.29,0.283,0.28]),
        'steep':0.84*np.array([0.60,0.45,0.32,0.283,0.28])}
Pg=np.array([r['Pg'] for r in ss.out['hourly']])
pol={k:np.array(v['N']) for k,v in ss.out['dispatch'].items()}
res={}
for name,tab in curves.items():
    L={k:float(np.sum(np.interp(Pg/(N*ss.Cb),bp,tab)*Pg*1e3)) for k,N in pol.items()}
    res[name]=dict(L=L, save_91=100*(1-L['9+1']/L['fixed40']), pen_92=100*(L['44:9+2 fan']/L['9+1']-1))
    print(name,{k:round(v) for k,v in L.items()},'saving 9+1 %.2f %%, 9+2 vs 9+1 %+.2f %%'%(res[name]['save_91'],res[name]['pen_92']))
json.dump(res,open('fuel_curve_sensitivity.json','w'),indent=1)
