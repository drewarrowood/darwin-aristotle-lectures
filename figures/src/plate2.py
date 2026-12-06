# Plate II: rudiments a student can look at. Schematic drawings, not to scale.
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, FancyBboxPatch, Rectangle, Circle, FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9})
paper='#f6f1e4'; ink='#2b2118'; rust='#a0522d'; mem='#c9d9e6'
fig=plt.figure(figsize=(15,10)); fig.patch.set_facecolor(paper)
def panel(rect,title):
    ax=fig.add_axes(rect); ax.set_facecolor(paper); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title,fontsize=10.5,color=ink,loc='left'); return ax
def lab(ax,xy,txt,xyt,**k):
    ax.annotate(txt,xy=xy,xytext=xyt,fontsize=8.3,color=ink,arrowprops=dict(arrowstyle='-',lw=.6,color=ink),**k)

# ---- (a) whale
ax=panel([0.02,0.53,0.31,0.42],'a. Baleen whale: teeth in the foetus, none in the adult')
ax.set_xlim(0,10); ax.set_ylim(0,8)
# foetal head (upper)
t=np.linspace(0,1,50)
up=np.c_[1+7*t, 6.2+0.9*np.sin(np.pi*t*0.9)]
lo=np.c_[1+7*t, 5.6-0.5*np.sin(np.pi*t*0.9)]
ax.plot(up[:,0],up[:,1],color=ink,lw=1.3); ax.plot(lo[:,0],lo[:,1],color=ink,lw=1.3)
ax.plot([8,8.6,8],[up[-1,1],5.9,lo[-1,1]],color=ink,lw=1.3)
ax.add_patch(Circle((6.6,6.6),0.18,fc=ink))  # eye
for x in np.linspace(1.4,5.4,11):
    yu=6.2+0.9*np.sin(np.pi*(x-1)/7*0.9); yl=5.6-0.5*np.sin(np.pi*(x-1)/7*0.9)
    ax.add_patch(Ellipse((x,yu-0.17),0.18,0.28,fc=rust,ec=ink,lw=.4))
    ax.add_patch(Ellipse((x,yl+0.17),0.18,0.28,fc=rust,ec=ink,lw=.4))
ax.text(8.9,6.0,'foetus',fontsize=8.5,style='italic',color=ink)
lab(ax,(3.2,6.75),'tooth germs in upper and lower jaws:\nformed, then resorbed before birth',(0.3,7.55))
# adult head (lower)
up=np.c_[1+7*t, 2.9+0.8*np.sin(np.pi*t*0.9)]
lo=np.c_[1+7*t, 1.6-0.6*np.sin(np.pi*t*0.9)]
ax.plot(up[:,0],up[:,1],color=ink,lw=1.3); ax.plot(lo[:,0],lo[:,1],color=ink,lw=1.3)
ax.plot([8,8.6,8],[up[-1,1],2.3,lo[-1,1]],color=ink,lw=1.3)
ax.add_patch(Circle((6.8,3.1),0.15,fc=ink))
for x in np.linspace(1.6,6.0,26):
    yu=2.9+0.8*np.sin(np.pi*(x-1)/7*0.9)
    ax.plot([x,x-0.05],[yu,yu-1.0],color='#6b5a45',lw=1.1)
ax.text(8.9,2.3,'adult',fontsize=8.5,style='italic',color=ink)
lab(ax,(3.0,2.4),'baleen plates hang from the upper jaw;\nno teeth at any age after birth',(0.3,0.2))

# ---- (b) calf
ax=panel([0.35,0.53,0.31,0.42],'b. Ox and calf: no upper front teeth')
ax.set_xlim(0,10); ax.set_ylim(0,8)
# adult jaws, front view schematic
ax.add_patch(FancyBboxPatch((1.0,5.4),5.0,0.8,boxstyle='round,pad=0.1',fc='#d8c3a5',ec=ink,lw=1))
ax.text(3.5,5.75,'dental pad (hard gum)',ha='center',fontsize=8.3,color=ink)
ax.plot([1,6],[5.3,5.3],color=ink,lw=1)
for i,x in enumerate(np.linspace(1.4,5.6,8)):
    ax.add_patch(Polygon([[x-0.22,3.6],[x+0.22,3.6],[x+0.17,5.15],[x-0.17,5.15]],fc='white',ec=ink,lw=.8))
ax.plot([1,6],[3.6,3.6],color=ink,lw=1)
ax.text(3.5,3.2,'lower jaw: six incisors and two incisor-like canines',ha='center',fontsize=8,color=ink)
ax.text(6.4,5.6,'upper jaw',fontsize=8.3,color=ink); ax.text(6.4,4.3,'lower jaw',fontsize=8.3,color=ink)
ax.text(0.2,6.9,'adult ox, front teeth (schematic, front view)',fontsize=8.5,style='italic',color=ink)
# foetal upper jaw section
ax.add_patch(Rectangle((1.0,0.8),5.0,1.4,fc='#e8d6bd',ec=ink,lw=1))
ax.plot([1,6],[0.8,0.8],color=ink,lw=1.4)
for x in np.linspace(1.6,5.4,4):
    ax.add_patch(Ellipse((x,1.35),0.45,0.6,fc=rust,ec=ink,lw=.5))
ax.text(0.2,2.6,'unborn calf, upper jaw cut through (schematic)',fontsize=8.5,style='italic',color=ink)
lab(ax,(3.75,1.35),'tooth germs that "never cut\nthrough the gums"\n(Origin 1859, p. 450)',(6.3,1.3))
ax.text(6.3,0.3,'gum surface',fontsize=8,color=ink)

# ---- (c) flightless beetle, dorsal
ax=panel([0.68,0.53,0.31,0.42],'c. Flightless ground beetle (dorsal view)')
ax.set_xlim(0,10); ax.set_ylim(0,10)
cx=5
def legs(ax,y,side,lenx,leny):
    s=1 if side>0 else -1
    ax.plot([cx+s*0.6,cx+s*(0.6+lenx),cx+s*(0.6+lenx+0.4)],[y,y+leny,y+leny-0.8],color=ink,lw=1.3,zorder=0.5)
# legs: pro (from pronotum), meso, meta (emerging below elytral margin)
for s in (1,-1):
    legs(ax,7.0,s,1.3,0.9); legs(ax,5.6,s,1.6,-0.2); legs(ax,4.8,s,1.8,-1.2)
ax.add_patch(Ellipse((cx,8.6),1.1,0.9,fc='#5b4a3a',ec=ink))       # head
ax.plot([cx-0.3,cx-1.2,cx-1.8],[9.0,9.6,9.9],color=ink,lw=1); ax.plot([cx+0.3,cx+1.2,cx+1.8],[9.0,9.6,9.9],color=ink,lw=1)
ax.add_patch(Polygon([[cx-0.25,9.0],[cx-0.05,9.45],[cx-0.05,9.0]],fc=ink)); ax.add_patch(Polygon([[cx+0.25,9.0],[cx+0.05,9.45],[cx+0.05,9.0]],fc=ink))
ax.add_patch(Ellipse((cx,7.3),2.0,1.6,fc='#6e5a46',ec=ink))       # pronotum
# elytra: right intact, left cut away
el=Ellipse((cx,4.2),2.6,5.2,fc='#7a6650',ec=ink,lw=1.2); ax.add_patch(el)
ax.add_patch(Rectangle((cx-1.35,1.5),1.35,5.3,fc=paper,ec='none'))
ax.add_patch(Ellipse((cx,4.2),2.6,5.2,fc='none',ec=ink,lw=0.8,ls='--'))
ax.add_patch(Rectangle((cx-1.3,1.6),1.3,5.1,fc='#efe4d0',ec='none'))  # abdomen exposed
for y in np.linspace(2.2,5.8,6): ax.plot([cx-1.15,cx],[y,y],color='#b9a88d',lw=.6)
ax.add_patch(Ellipse((cx-0.55,5.55),0.7,0.38,fc=mem,ec=ink,lw=.6,angle=20))  # wing vestige
ax.plot([cx,cx],[1.6,6.8],color=ink,lw=1.6)  # suture
lab(ax,(cx-0.55,5.55),'hind wing reduced to a\nscrap of membrane',(0.0,6.3))
lab(ax,(cx,3.0),'wing-cases (elytra) joined\nalong the midline: "firmly\nsoldered together" (p. 451)',(6.6,1.0))
lab(ax,(cx-0.9,3.0),'left wing-case\ncut away',(0.0,2.4))
lab(ax,(cx+0.9,7.3),'pronotum (first segment\nof thorax)',(6.8,8.2))
ax.text(0.0,9.3,'six legs, one pair on each\nthoracic segment',fontsize=8,color=ink)

# ---- (d) winged relative
ax=panel([0.02,0.05,0.31,0.42],'d. A flying relative, wings spread (for comparison)')
ax.set_xlim(0,10); ax.set_ylim(0,10)
for s in (1,-1):
    legs(ax,7.0,s,1.3,0.9); legs(ax,5.6,s,1.6,-0.2); legs(ax,4.8,s,1.8,-1.2)
ax.add_patch(Ellipse((cx,8.6),1.0,0.8,fc='#5b4a3a',ec=ink))
ax.plot([cx-0.3,cx-1.2,cx-1.8],[9.0,9.6,9.9],color=ink,lw=1); ax.plot([cx+0.3,cx+1.2,cx+1.8],[9.0,9.6,9.9],color=ink,lw=1)
ax.add_patch(Ellipse((cx,7.3),1.8,1.4,fc='#6e5a46',ec=ink))
for s in (1,-1):
    w=Polygon([[cx+s*0.3,6.3],[cx+s*4.6,5.6],[cx+s*4.4,3.4],[cx+s*1.2,2.2],[cx+s*0.3,4.5]],fc=mem,ec=ink,lw=.8,alpha=.9); ax.add_patch(w)
    for v in [(5.4,4.4),(4.6,3.6),(3.8,3.0)]:
        ax.plot([cx+s*0.4,cx+s*v[0]*0.8],[6.0,v[1]],color='#7f95a8',lw=.6)
    ax.add_patch(Ellipse((cx+s*1.5,5.9),0.9,3.0,angle=s*35,fc='#7a6650',ec=ink,zorder=3))
ax.add_patch(Ellipse((cx,4.3),1.3,3.6,fc='#efe4d0',ec=ink))
lab(ax,(cx+3.5,4.4),'membranous hind wings:\nthe flying wings',(7.2,1.2))
ax.text(0.0,0.6,'middle and hind legs lie\nunder the spread wings',fontsize=8,color=ink)
lab(ax,(cx-1.9,5.4),'wing-cases (elytra) held up\nand apart in flight; free,\nnot joined',(0.0,8.6))

# ---- (e) bile
ax=panel([0.36,0.05,0.62,0.42],'e. Bile: one fluid, a use and a waste (Wilson\'s ledger, row 15: SPLIT)')
ax.set_xlim(0,20); ax.set_ylim(0,9)
ax.add_patch(Ellipse((3,6),5,3,fc='#8b4c39',ec=ink)); ax.text(3,6,'liver',ha='center',va='center',color='white',fontsize=10)
ax.add_patch(Ellipse((4.2,3.6),1.2,1.8,fc='#6f8f3a',ec=ink)); ax.text(4.2,1.9,'gall-bladder\n(stores bile)',ha='center',fontsize=8,color=ink)
ax.add_patch(FancyBboxPatch((7,2.8),5,1.2,boxstyle='round,pad=0.2',fc='#e7c9a9',ec=ink)); ax.text(9.5,3.4,'small intestine',ha='center',va='center',fontsize=9)
ax.add_patch(FancyArrowPatch((4.6,4.6),(7.2,3.6),arrowstyle='->',mutation_scale=12,color=ink))
ax.text(5.2,4.6,'bile duct',fontsize=8,color=ink)
ax.add_patch(FancyBboxPatch((13,5.2),6.6,3.0,boxstyle='round,pad=0.2',fc='#eef3e2',ec=ink))
ax.text(13.2,7.8,'USE: bile salts',fontsize=9.5,weight='bold',color=ink)
ax.text(13.2,5.4,'break fat into fine droplets so that\nenzymes can digest it and fat-soluble\nvitamins are taken up; most are\nreabsorbed in the gut and used again.\n"Not for the sake of anything": MISS',fontsize=8,color=ink)
ax.add_patch(FancyBboxPatch((13,0.6),6.6,3.6,boxstyle='round,pad=0.2',fc='#f3e3d6',ec=ink))
ax.text(13.2,3.8,'WASTE: bile pigments, cholesterol',fontsize=9.5,weight='bold',color=ink)
ax.text(13.2,0.8,'bilirubin comes from the haem of worn-out\nred blood cells; the liver puts it into bile\nand it leaves in the faeces (its products give\nfaeces their brown colour). Surplus\ncholesterol also leaves this way.\n"A residue": HIT',fontsize=8,color=ink)
ax.add_patch(FancyArrowPatch((12.2,3.7),(13,6.4),arrowstyle='->',mutation_scale=12,color=ink))
ax.add_patch(FancyArrowPatch((12.2,3.1),(13,2.4),arrowstyle='->',mutation_scale=12,color=ink))
ax.text(0.2,0.6,'Aristotle, PA IV.2 677a15–17: "nature sometimes uses even residues\nfor benefit, but not everything is to be sought for the sake of something."\n(Rendering of the Greek in this lecture.) Both halves fit this fluid.',fontsize=8.3,color=ink,style='italic')

fig.text(0.5,0.985,'Plate II. Rudiments and residues: parts with the form of an organ, without its use',ha='center',va='top',fontsize=13,color=ink)
fig.text(0.5,0.006,'Schematic drawings made for these lectures (Python/matplotlib), not to scale and not traced from any specimen. a–d after the cases in Origin (1859), ch. XIII, pp. 450–451.\n'
 'Insects: six legs on the thorax; beetles have hardened fore-wings (elytra) over membranous hind wings.',ha='center',fontsize=8,color=ink)
plt.savefig('../plate-2-rudiments-and-residues.png',dpi=150,facecolor=paper)
