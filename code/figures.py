import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from dynamics import simulate, metrics
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','DejaVu Serif'],'font.size':8,
                     'axes.linewidth':0.6,'lines.linewidth':1.0,'savefig.dpi':600,'legend.fontsize':7})
W=3.45
ss=json.load(open('steady_state_results.json')); ev=json.load(open('corrected_events.json'))['events']
OUT='../fig/'
# ---------- Fig 1: single-line diagram ----------
fig,ax=plt.subplots(figsize=(W,1.55)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,3.2)
def bus(x,lbl): ax.plot([x,x],[1.1,2.5],'k',lw=2.2); ax.text(x,2.65,lbl,ha='center',fontsize=7)
for x,l in [(1.6,'B1'),(4.0,'B2'),(6.2,'B3'),(8.4,'B4')]: bus(x,l)
ax.set_xlim(0,10.6)
c=plt.Circle((0.6,1.8),0.38,fill=False,lw=0.9); ax.add_patch(c); ax.text(0.6,1.8,'G',ha='center',va='center',fontsize=8)
ax.text(0.6,0.95,'10 blocks\n4×UTE 550',ha='center',va='top',fontsize=6)
ax.plot([0.98,1.6],[1.8,1.8],'k',lw=0.8)
for xc in (2.55,2.95): ax.add_patch(plt.Circle((xc,1.8),0.28,fill=False,lw=0.8))
ax.plot([1.6,2.27],[1.8,1.8],'k',lw=0.8); ax.plot([3.23,4.0],[1.8,1.8],'k',lw=0.8)
ax.text(2.75,1.25,'10 transf.\n0.48/13.8 kV',ha='center',va='top',fontsize=6)
ax.plot([4.0,6.2],[1.8,1.8],'k',lw=0.8); ax.text(5.1,1.9,'LT-1, 2 km',ha='center',fontsize=6)
ax.plot([6.2,8.4],[1.8,1.8],'k',lw=0.8); ax.text(7.3,1.9,'LT-2, 3 km',ha='center',fontsize=6)
for x,l in [(4.0,'50 %'),(6.2,'30 %'),(8.4,'20 %')]:
    ax.annotate('',xy=(x+0.45,0.85),xytext=(x,1.3),arrowprops=dict(arrowstyle='-|>',lw=0.7,color='k')); ax.plot([x,x+0.0],[1.3,1.3],'k')
    ax.text(x+0.5,0.75,l,fontsize=6,va='top')
ax.plot([8.4,9.5],[2.2,2.2],'k',lw=0.7); ax.plot([9.5,9.5],[2.2,1.95],'k',lw=0.7)
ax.plot([9.35,9.65],[1.95,1.95],'k',lw=0.8); ax.plot([9.35,9.65],[1.85,1.85],'k',lw=0.8)
ax.text(9.5,1.7,'2 Mvar\nbank',fontsize=6,va='top',ha='center')
ax.text(9.85,2.3,'festival +2 MW',fontsize=6,ha='center',va='bottom')
fig.savefig(OUT+'fig1_sld.png',bbox_inches='tight'); plt.close()

# ---------- Fig 2: 24-h operation ----------
h=np.array([r['h'] for r in ss['hourly']]); Pg=np.array([r['Pg'] for r in ss['hourly']]); P=np.array([r['P'] for r in ss['hourly']])
V4=np.array([r['Vmin'] for r in ss['hourly']])
d91=ss['dispatch']['9+1']; d40=ss['dispatch']['fixed40']
fig,(a1,a2)=plt.subplots(2,1,figsize=(W,3.3),sharex=True)
a1.step(h,Pg,where='post',color='k',label='Terminal generation')
a1.step(h,np.array(d91['N'])*1.6096-1.6096,where='post',color='0.45',ls='--',label='N−1 capacity, 9+1')
a1.axhline(14.49,color='0.6',ls=':',lw=0.8); a1.text(0.3,14.6,'N−1 capacity, 10 blocks (14.49 MW)',fontsize=6)
a1.set_ylabel('Power (MW)'); a1.set_ylim(5,16.5); a1.legend(loc='lower center',frameon=False)
a1.axvspan(18,22,color='0.9',lw=0); a1.text(18.3,15.6,'festival',fontsize=6)
a2.step(h,100*np.array(d91['load']),where='post',color='k',label='Unit loading, 9+1')
a2.step(h,100*np.array(d40['load']),where='post',color='0.5',ls='--',label='Unit loading, 40 fixed')
a2.axhline(70,color='0.6',ls=':',lw=0.8); a2.set_ylabel('Loading (% Prime)'); a2.set_ylim(35,112)
a2b=a2.twinx(); a2b.plot(h+0.5,V4,'k^',ms=2.5,label='$V_{B4}$'); a2b.axhline(0.93,color='k',lw=0.6,ls='-.')
a2b.set_ylabel('$V_{B4}$ (pu)'); a2b.set_ylim(0.90,1.02)
a2.axvspan(18,22,color='0.9',lw=0)
l1,lb1=a2.get_legend_handles_labels(); l2,lb2=a2b.get_legend_handles_labels(); a2.legend(l1+l2,lb1+lb2,loc='upper left',frameon=False,ncol=3,fontsize=5.8,columnspacing=0.8)
a2.set_xlabel('Hour of day'); a2.set_xlim(0,24); a2.set_xticks(range(0,25,3))
fig.tight_layout(h_pad=0.3); fig.savefig(OUT+'fig2_24h.png',bbox_inches='tight'); plt.close()

# ---------- Fig 3: frequency responses ----------
fig,axs=plt.subplots(2,1,figsize=(W,3.8),sharex=True)
for ax,(c,d) in zip(axs,ev.items()):
    for (kp,ki,ls,lab) in [(2,0.5,'--','trial (2, 0.5)'),(5,1.25,'-','proposed (5, 1.25)')]:
        for H,col in [(0.5,'k'),(1.5,'0.55')]:
            t,f,_=simulate(H,kp,ki,d['Pm0'],d['dP'],Pmax=0.88,Td=0.05,dt=5e-4)
            ax.plot(t-1,f,ls=ls,color=col,label=f'{lab}, H = {H} s')
    ax.axhspan(58.8,61.2,color='0.92',lw=0); ax.axhline(54,color='k',lw=0.6,ls=':')
    ax.set_ylabel('f (Hz)'); ax.set_ylim(53.5,61.5)
    ax.text(0.98,0.12,'(a) C5, festival step' if c=='C5' else '(b) C6, block trip at peak',transform=ax.transAxes,ha='right',fontsize=7)
axs[0].legend(loc='lower center',bbox_to_anchor=(0.5,1.0),frameon=False,fontsize=6.5,ncol=2,columnspacing=1.0,handlelength=2.2)
axs[1].set_xlabel('Time after event (s)'); axs[1].set_xlim(-0.5,12)
fig.tight_layout(h_pad=0.3); fig.savefig(OUT+'fig3_freq.png',bbox_inches='tight'); plt.close()

# ---------- Fig 4: G2 map ----------
z=np.load('tuning_map.npz'); K=z['Kps']; I=z['Kis']
n_ok=z['ok50'].sum(axis=0)   # number of H values (of 11) compliant, Td = 0.05 s, both events
fig,ax=plt.subplots(figsize=(W,2.5))
im=ax.pcolormesh(I,K,n_ok,cmap='Greys_r',vmin=0,vmax=11,shading='nearest')
cb=fig.colorbar(im,ax=ax,pad=0.02); cb.set_label('H values meeting G2 (of 11)')
rob=z['okall'].all(axis=0)
ax.contour(I,K,rob.astype(float),levels=[0.5],colors='k',linewidths=1.2,linestyles='--')
ax.plot(0.5,2,'ko',mfc='w',ms=5); ax.annotate('trial',(0.5,2),(0.9,1.2),fontsize=7,color='w',arrowprops=dict(arrowstyle='-',lw=0.5,color='w'))
ax.plot(1.25,5,'k*',ms=9); ax.annotate('proposed',(1.25,5),(1.9,6.9),fontsize=7,arrowprops=dict(arrowstyle='-',lw=0.5))
ax.set_xlabel('$K_i$'); ax.set_ylabel('$K_p$')
fig.tight_layout(); fig.savefig(OUT+'fig4_map.png',bbox_inches='tight'); plt.close()
print('ok')
