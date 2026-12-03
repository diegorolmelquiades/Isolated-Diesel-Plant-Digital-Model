"""Steady-state studies of the isolated diesel plant (independent of Simulink).
Backward/forward sweep load flow (constant-power loads), N-1 sizing, 9+1 dispatch,
fuel, cost and CO2. All inputs from dados_cenarios.m / curva_carga_24h.csv / datasheet [21]."""
import numpy as np, csv, json, sys
Sb = 100.0                      # MVA
Zb = 13.8**2/Sb                 # ohm
# equivalent transformer: Z = 6.962 % on 20.5 MVA, X/R = 10
S_tr = np.array([2000,2000,2000,2000,2500]+[2000]*5)*1e-3
Z_tr = np.array([7.10,7.03,6.86,6.90,6.90]+[6.97]*5)/100
Zeq = S_tr.sum()/np.sum(S_tr/Z_tr)              # pu on 20.5 MVA
Zeq100 = Zeq*Sb/S_tr.sum()
R12 = Zeq100/np.sqrt(101); X12 = 10*R12
Z12 = R12+1j*X12
Z23 = (0.27+1j*0.38)*2/Zb
Z34 = (0.27+1j*0.38)*3/Zb
G_fe = (S_tr.sum()/500)/Sb      # magnetizing branch Rm = 500 pu (iron loss) at B2
tanphi = np.tan(np.arccos(0.95))

def loadflow(P_MW, fest_MW=0.0, Qcap_Mvar=0.0, tol=1e-10):
    """Radial B1-B2-B3-B4, loads 50/30/20 % at B2/B3/B4 (constant P,Q), festival + bank at B4."""
    P = np.array([0.5,0.3,0.2])*P_MW; P[2] += fest_MW
    S = (P + 1j*P*tanphi)/Sb
    S[2] += -1j*Qcap_Mvar/Sb   # bank modelled as constant-Q injection (checked below with const-Y)
    V = np.ones(4, complex)
    for _ in range(200):
        I2, I3, I4 = np.conj(S[0]/V[1]) + G_fe*V[1], np.conj(S[1]/V[2]), np.conj(S[2]/V[3])
        I34 = I4; I23 = I3+I34; I12 = I2+I23
        Vn = V.copy(); Vn[1] = V[0]-Z12*I12; Vn[2] = Vn[1]-Z23*I23; Vn[3] = Vn[2]-Z34*I34
        if np.max(abs(Vn-V)) < tol: V = Vn; break
        V = Vn
    Sg = V[0]*np.conj(I12)
    loss = {'trafo': (abs(I12)**2*R12)*Sb, 'iron': G_fe*abs(V[1])**2*Sb,
            'LT1': abs(I23)**2*Z23.real*Sb, 'LT2': abs(I34)**2*Z34.real*Sb}
    I_LT1_A = abs(I23)*Sb*1e3/(np.sqrt(3)*13.8)
    return dict(V=abs(V), Pg=Sg.real*Sb, Qg=Sg.imag*Sb, loss=loss, Ploss=sum(loss.values()), I_LT1=I_LT1_A)

def loadflow_capY(P_MW, fest_MW, Qcap_Mvar):
    """Same, capacitor as constant admittance (as in Simscape RLC load)."""
    Q = Qcap_Mvar
    for _ in range(50):
        r = loadflow(P_MW, fest_MW, Q); Qn = Qcap_Mvar*r['V'][3]**2
        if abs(Qn-Q) < 1e-9: break
        Q = Qn
    return r

# ---------------- generator data (datasheet [21]) ----------------
S_unit = 0.503   # MVA Prime
P_prime = 0.8*S_unit            # 0.4024 MWe
P_cop = 0.308                   # MWe COP (datasheet)
Cb = 4*P_prime                  # block, MW

hours, fac, temp = [], [], []
with open(sys.argv[1] if len(sys.argv)>1 else 'curva_carga_24h.csv') as f:
    for r in csv.DictReader(f):
        hours.append(int(r['hora'])); fac.append(float(r['fator_carga'])); temp.append(float(r['temp_ambiente_C']))
hours=np.array(hours); fac=np.array(fac); temp=np.array(temp)
fest = np.where((hours>=18)&(hours<22), 2.0, 0.0)
P_load = 12*fac + fest

out = {}
# base case and festival
c1 = loadflow(12.0); out['C1'] = c1
c3c = loadflow_capY(12.0, 2.0, 2.0); c3n = loadflow(12.0, 2.0, 0.0)
out['C3_cap'] = c3c; out['C3_nocap'] = c3n

# hourly LF (bank on only in festival)
rows = []
for k,h in enumerate(hours):
    r = loadflow_capY(12*fac[k], fest[k], 2.0 if fest[k]>0 else 0.0)
    rows.append(dict(h=int(h), P=P_load[k], Pg=r['Pg'], loss=r['Ploss'], Vmin=r['V'][3], V=r['V'].tolist(), T=temp[k]))
Pg = np.array([r['Pg'] for r in rows])

# ---------------- N-1 sizing sensitivity at peak ----------------
Pg_peak = Pg.max()
def cap(units_after, p): return units_after*p
sens = [
 ('Prime, no auxiliary deduction', 36, P_prime),
 ('Prime, 3 % fan load (estimate)', 36, P_prime*0.97),
 ('Prime, 5 % temperature derating', 36, P_prime*0.95),
 ('COP rating (datasheet)', 36, P_cop),
 ('11 blocks, Prime', 40, P_prime),
 ('11 blocks, Prime, 3 % fan', 40, P_prime*0.97),
 ('12 blocks, COP', 44, P_cop),
]
out['sens'] = [dict(case=c, n=n, p=p*1e3, cap=cap(n,p), margin=100*(cap(n,p)-Pg_peak)/Pg_peak) for c,n,p in sens]
out['Pg_peak']=Pg_peak

# ---------------- dispatch 9+1 vs 40 fixed ----------------
cons_bp = np.array([0.10,0.25,0.50,0.75,1.00]); cons_tab = 0.84*np.array([0.50,0.38,0.30,0.283,0.28])
def sfc(load): return np.interp(load, cons_bp, cons_tab)   # L/kWh vs loading (Prime basis)
def dispatch(Nbase, Nmax=10, hyst=0.90, cb=Cb):
    N = Nbase; Nh = []
    for p in Pg:
        while N < Nmax and (N-1)*cb < p: N += 1
        while N > Nbase and (N-2)*cb*hyst >= p: N -= 1
        Nh.append(N)
    return np.array(Nh)
res = {}
for name, Nh in [('fixed40', np.full(24,10)), ('9+1', dispatch(9)), ('8+2', dispatch(8)),
                 ('44:9+2 fan', dispatch(9, 11, cb=0.97*Cb)), ('fixed44', np.full(24,11))]:
    load = Pg/(Nh*Cb)
    L = np.sum(sfc(load)*Pg*1e3)
    res[name] = dict(N=Nh.tolist(), load=load.tolist(), mean_load=float(np.mean(load)), L_day=float(L),
                     margin_min=float(np.min(((Nh-1)*Cb-Pg)/Pg)*100), unit_hours=int(np.sum(Nh*4)))
price = 7.32; ef = 2.68  # R$/L (ANP national retail average, week ending 24/10/2026), kg CO2/L (IPCC 2006, density 0.84)
for v in res.values():
    v['cost_day']=v['L_day']*price; v['CO2_t_day']=v['L_day']*ef/1e3
    v['L_year']=v['L_day']*365; v['sfc_mean']=v['L_day']/(Pg.sum()*1e3)
out['dispatch']=res
out['hourly']=rows
out['energy_MWh']=float(Pg.sum()); out['load_MWh']=float(P_load.sum())
json.dump(out, open('steady_state_results.json','w'), indent=1, default=lambda o: o.tolist() if hasattr(o,'tolist') else float(o))

print('Zeq100=%.4f R=%.5f X=%.5f'%(Zeq100,R12,X12))
for k in ['C1','C3_cap','C3_nocap']:
    r=out[k]; print(k, np.round(r['V'],4), 'Pg=%.4f Ploss=%.4f'%(r['Pg'],r['Ploss']), {a:round(b,4) for a,b in r['loss'].items()}, 'I_LT1=%.0f A'%r['I_LT1'])
print('Pg peak %.3f MW'%Pg_peak)
for s in out['sens']: print('%-36s %d x %.1f kW = %.2f MW  %+.1f %%'%(s['case'],s['n'],s['p'],s['cap'],s['margin']))
for n,v in res.items(): print(n, v['N'], 'mean load %.3f'%v['mean_load'], 'L/day %.0f'%v['L_day'], 'sfc %.4f'%v['sfc_mean'], 'min N-1 margin %.2f %%'%v['margin_min'], 'R$ %.0f/day CO2 %.2f t/day'%(v['cost_day'],v['CO2_t_day']))
print('saving 9+1 vs fixed: %.2f %%'%(100*(1-res['9+1']['L_day']/res['fixed40']['L_day'])))
print('Vmin hourly', min(r['Vmin'] for r in rows), [round(r['Vmin'],4) for r in rows])
print('losses hourly', [round(r['loss'],3) for r in rows])
print('energy gen MWh %.2f load %.2f'%(Pg.sum(),P_load.sum()))
