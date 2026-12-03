import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from dynamics import simulate
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':4.2,'axes.linewidth':0.4,'lines.linewidth':0.6})
ev=json.load(open('corrected_events.json'))['events']; z=np.load('tuning_map.npz')
fig=plt.figure(figsize=(1328/400,531/400),dpi=400)
ax0=fig.add_axes([0.01,0.05,0.30,0.9]); ax0.axis('off')
ax0.text(0,0.97,'Isolated diesel plant, Amazon',fontsize=5,weight='bold',va='top')
ax0.text(0,0.80,'40 × 402 kWe sets (10 blocks)\n12 MW peak + 2 MW festival\n9+1 block commitment\nH unknown: 0.5–1.5 s\nEngine dead time 0–75 ms',va='top',linespacing=1.5)
ax0.text(0,0.22,'Proposed tuning (Kp = 5, Ki = 1.25)\nconfirmed in three-phase EMT model',va='top',style='italic',linespacing=1.4)
ax1=fig.add_axes([0.36,0.18,0.25,0.68])
n=z['ok50'].sum(axis=0); ax1.pcolormesh(z['Kis'],z['Kps'],n,cmap='Greys_r',vmin=0,vmax=11,shading='nearest')
ax1.contour(z['Kis'],z['Kps'],(z['score']>-1).astype(float),levels=[0.5],colors='k',linewidths=0.6,linestyles='--')
ax1.plot(0.5,2,'ko',mfc='w',ms=2.5); ax1.plot(1.25,5,'k*',ms=4)
ax1.set_xlabel('$K_i$',labelpad=1); ax1.set_ylabel('$K_p$',labelpad=1); ax1.tick_params(length=1.5,pad=1)
ax1.set_title('ISO 8528-5 G2 map',fontsize=4.6,pad=2)
ax2=fig.add_axes([0.68,0.18,0.30,0.68]); d=ev['C5']
for kp,ki,ls in [(2,0.5,'--'),(5,1.25,'-')]:
    for H,col in [(0.5,'k'),(1.5,'0.5')]:
        t,f,_=simulate(H,kp,ki,d['Pm0'],d['dP'],Pmax=0.88,Td=0.05,dt=1e-3); ax2.plot(t-1,f,ls=ls,color=col)
ax2.axhspan(58.8,61.2,color='0.9',lw=0); ax2.set_xlim(0,10); ax2.set_ylim(54,61.5)
ax2.set_xlabel('t (s)',labelpad=1); ax2.set_ylabel('f (Hz)',labelpad=1); ax2.tick_params(length=1.5,pad=1)
ax2.set_title('Festival step, H = 0.5 and 1.5 s',fontsize=4.6,pad=2); ax2.text(9.8,54.4,'dashed: trial  solid: proposed',ha='right',fontsize=3.8)
fig.savefig('../graphical_abstract.png',dpi=400); print('ok')
