"""Cross-check of the independent load flow against the powergui Load Flow reported in AP2
(C1, with the four 50 kW numerical-stability loads included as in the Simscape model)."""
import numpy as np, steady_state as ss
def lf_with_stab():
    # emulate stability loads: +0.05 MW resistive at B2,B3,B4 and +0.05 MW at B1 terminal
    P_MW=12.0
    P=np.array([0.5,0.3,0.2])*P_MW
    S=(P+1j*P*ss.tanphi)/ss.Sb
    V=np.ones(4,complex); g=0.05/ss.Sb
    for _ in range(300):
        I2=np.conj(S[0]/V[1])+ss.G_fe*V[1]+g*V[1]; I3=np.conj(S[1]/V[2])+g*V[2]; I4=np.conj(S[2]/V[3])+g*V[3]
        I34=I4; I23=I3+I34; I12=I2+I23
        Vn=V.copy(); Vn[1]=V[0]-ss.Z12*I12; Vn[2]=Vn[1]-ss.Z23*I23; Vn[3]=Vn[2]-ss.Z34*I34
        if np.max(abs(Vn-V))<1e-12: V=Vn;break
        V=Vn
    Pg=(V[0]*np.conj(I12)).real*ss.Sb+0.05
    return abs(V),Pg
V,Pg=lf_with_stab()
sim=dict(V=[1.0,0.9805,0.9536,0.9374],Pg=12.4586)
print('V ROM',np.round(V,4),'powergui',sim['V'],'dV max %.4f'%np.max(abs(V-np.array(sim['V']))))
print('Pg ROM %.4f powergui %.4f err %.3f %%'%(Pg,sim['Pg'],100*(Pg-sim['Pg'])/sim['Pg']))
