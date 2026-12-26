import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch, Wedge
W,H=6.64,2.655
fig=plt.figure(figsize=(W,H),dpi=400); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1328); ax.set_ylim(0,531); ax.axis('off')
ax.add_patch(Rectangle((0,0),1328,531,color='#F4F8F6'))
# --- panel 1: river + forest + plant
ax.add_patch(Polygon([(0,0),(440,0),(440,70),(300,95),(150,80),(0,105)],color='#7FB3D5'))
for x,y,s in [(25,330,38),(70,360,46),(120,335,40),(380,350,44),(415,320,34),(40,250,30),(405,250,30)]:
    ax.add_patch(Rectangle((x-4,y-s*0.9),8,s*0.6,color='#6E4B2A'))
    ax.add_patch(Circle((x,y),s*0.55,color='#2E8B57'))
# plant building
ax.add_patch(Rectangle((95,120),270,150,color='#D5DBDB',ec='#566573',lw=1.5))
ax.add_patch(Polygon([(95,270),(230,320),(365,270)],color='#A6ACAF',ec='#566573',lw=1.5))
for i in range(10):
    x=110+(i%5)*50; y=135+(i//5)*65
    ax.add_patch(FancyBboxPatch((x,y),38,48,boxstyle='round,pad=2',color='#F39C12' if i<9 else '#BDC3C7',ec='#7E5109',lw=1))
ax.add_patch(Rectangle((330,270),14,70,color='#566573')); 
for k,(dx,dy,r) in enumerate([(337,355,10),(345,375,14),(358,400,18)]): ax.add_patch(Circle((dx,dy),r,color='#AAB7B8',alpha=0.7))
ax.text(230,470,'40 diesel sets · 10 blocks',ha='center',fontsize=9,weight='bold',color='#1B4F72')
ax.text(230,440,'isolated Amazon grid',ha='center',fontsize=8,color='#1B4F72')
# arrow
def arr(x0,x1,y=280): ax.add_patch(FancyArrowPatch((x0,y),(x1,y),arrowstyle='simple,head_width=14,head_length=14,tail_width=6',color='#1B4F72'))
arr(455,505)
# --- panel 2: three cross-checked models
cx,cy=640,280
pts={'Load\nflow':(cx,cy+105),'Reduced-\norder\nmodel':(cx-120,cy-85),'3-phase\nEMT':(cx+120,cy-85)}
cols=['#2874A6','#8E44AD','#C0392B']
P=list(pts.values())
for i in range(3):
    a,b=P[i],P[(i+1)%3]
    import math
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; r=66
    ax.add_patch(FancyArrowPatch((a[0]+ux*r,a[1]+uy*r),(b[0]-ux*r,b[1]-uy*r),arrowstyle='<|-|>,head_width=4,head_length=6',color='#566573',lw=2.5,shrinkA=0,shrinkB=0))
for (lab,(x,y)),c in zip(pts.items(),cols):
    ax.add_patch(Circle((x,y),58,color=c)); ax.text(x,y,lab,ha='center',va='center',fontsize=6.8,color='white',weight='bold')
ax.text(cx,470,'cross-checked models',ha='center',fontsize=9,weight='bold',color='#1B4F72')
arr(790,840)
# --- panel 3: robust tuning shield over inertia range
sx,sy=1075,260
ax.add_patch(Polygon([(sx-95,sy+130),(sx+95,sy+130),(sx+95,sy+10),(sx,sy-120),(sx-95,sy+10)],color='#27AE60',ec='#145A32',lw=2))
ax.plot([sx-45,sx-10,sx+50],[sy+25,sy-15,sy+75],color='white',lw=7,solid_capstyle='round')
ax.text(sx,sy+105,'PI governor',ha='center',fontsize=8,color='white',weight='bold')
# inertia range bar
y0=95
ax.add_patch(FancyBboxPatch((880,y0-8),400,16,boxstyle='round,pad=1',color='#D5DBDB'))
ax.add_patch(FancyBboxPatch((880,y0-8),400,16,boxstyle='round,pad=1',color='#27AE60',alpha=0.9))
ax.add_patch(FancyBboxPatch((920,y0-30),280,12,boxstyle='round,pad=1',color='#E74C3C',alpha=0.85))
ax.text(870,y0,'H',ha='right',va='center',fontsize=9,style='italic',color='#145A32',weight='bold')
ax.text(880,y0+22,'0.5 s',fontsize=7,color='#145A32'); ax.text(1280,y0+22,'1.5 s',fontsize=7,ha='right',color='#145A32')
ax.text(1060,y0-55,'trial tuning: 0.6–1.3 s only',fontsize=7,ha='center',color='#922B21')
ax.text(sx,470,'ISO 8528-5 G2 compliance',ha='center',fontsize=9,weight='bold',color='#1B4F72')
ax.text(sx,440,'robust to unknown inertia',ha='center',fontsize=8,color='#1B4F72')
fig.savefig('Graphical_Abstract.png',dpi=400,facecolor='#F4F8F6')
