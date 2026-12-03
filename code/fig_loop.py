import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','DejaVu Serif'],'mathtext.fontset':'dejavuserif','font.size':5.6,'savefig.dpi':600})
fig,ax=plt.subplots(figsize=(3.45,1.75)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,5.2); ax.set_aspect('equal')
K=dict(arrowstyle='-|>',lw=0.6,color='k',shrinkA=0,shrinkB=0)
def box(x,y,w,t):
    ax.add_patch(Rectangle((x-w/2,y-0.45),w,0.9,fill=False,lw=0.7)); ax.text(x,y,t,ha='center',va='center')
def ar(p,q): ax.annotate('',xy=q,xytext=p,arrowprops=K)
def sm(x,y): ax.add_patch(Circle((x,y),0.25,fill=False,lw=0.7)); ax.text(x,y,'+',ha='center',va='center',fontsize=6)
y1,y2=3.7,1.3
ax.text(0.05,y1+0.15,r'$\omega_{ref}$'); ar((0.05,y1),(0.75,y1)); sm(1.0,y1)
box(2.45,y1,1.9,'$K_p+K_i/s$\n(±0.3 pu)'); ar((1.25,y1),(1.5,y1))
sm(4.05,y1); ar((3.4,y1),(3.8,y1)); ar((4.05,y1+1.1),(4.05,y1+0.25)); ax.text(4.15,y1+0.75,r'$P_{ref}=P_{m0}$')
box(5.55,y1,1.6,'rate limit\n±0.5 pu/s'); ar((4.3,y1),(4.75,y1))
box(7.4,y1,1.2,r'$e^{-sT_d}$'); ar((6.35,y1),(6.8,y1))
ar((8.0,y1),(9.3,y1)); ax.plot([9.3,9.3],[y1,y2],'k',lw=0.6)
box(8.3,y2,1.6,r'$\frac{1}{1+sT_m}$'); ar((9.3,y2),(9.1,y2))
box(6.45,y2,1.3,'sat\n0–0.88'); ar((7.5,y2),(7.1,y2))
sm(4.9,y2); ar((5.6,y2),(5.15,y2)); ax.text(5.28,y2+0.12,r'$P_m$')
box(3.35,y2,1.4,r'$\frac{1}{2Hs}$'); ar((4.65,y2),(4.05,y2))
ax.plot([2.65,1.0],[y2,y2],'k',lw=0.6); ar((1.0,y2),(1.0,y1-0.25)); ax.text(1.12,y1-0.65,'−',fontsize=7); ax.text(1.65,y2+0.15,r'$\omega$')
ax.text(4.9,y2-1.05,r'$P_e$',ha='center'); ar((4.9,y2-0.8),(4.9,y2-0.25)); ax.text(5.0,y2-0.55,'−',fontsize=7)
fig.savefig('../fig/fig5_loop.png',bbox_inches='tight'); print('ok')
