# Plate III: classification as genealogy.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import matplotlib.image as mpimg
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9})
paper='#f6f1e4'; ink='#2b2118'; rust='#a0522d'
fig=plt.figure(figsize=(15,11)); fig.patch.set_facecolor(paper)
# A: Darwin's diagram
ax=fig.add_axes([0.02,0.47,0.60,0.47]); ax.imshow(mpimg.imread('../origin-1859-diagram-commons.jpg')); ax.axis('off')
ax.set_title('A. The single diagram of the Origin (1859), facing p. 117',loc='left',fontsize=10.5,color=ink)
# A notes
ax=fig.add_axes([0.63,0.47,0.36,0.47]); ax.axis('off'); ax.set_facecolor(paper)
ax.text(0,0.98,"How to read it",fontsize=10.5,weight='bold',color=ink,va='top')
ax.text(0,0.91,
"• A–L along the bottom: eleven species of one large genus.\n"
"• Each interval between the lines I–XIV may stand for \"a thousand\n"
"  generations; but it would have been better if each had\n"
"  represented ten thousand\" (p. 117).\n"
"• Dotted fans: varieties produced in each interval. Most die out;\n"
"  a few, the most diverged, are kept and branch again.\n"
"• A and I leave many descendants (a¹⁴…m¹⁴, n¹⁴…z¹⁴); F goes\n"
"  on almost unchanged; the rest leave none.\n"
"• At the top the descendants of A and of I are so different\n"
"  that a naturalist would rank them as two genera or more.\n"
"• The broken lines below A–L meet at one supposed parent\n"
"  species of an earlier genus (p. 124).\n\n"
"Read it as a classification: every group of names at the top\n"
"is a set of descendants of one point lower down. Groups are\n"
"either one inside another or apart. That is the shape a\n"
"classification takes when it is genealogical (Origin, ch. XIII,\n"
"p. 420: \"all true classification is genealogical\").",fontsize=8.8,color=ink,va='top',linespacing=1.35)
# B: tree to nested sets
ax=fig.add_axes([0.02,0.04,0.46,0.39]); ax.set_xlim(0,12); ax.set_ylim(0,10); ax.axis('off')
ax.set_title('B. A tree of descent and the groups it makes',loc='left',fontsize=10.5,color=ink)
taxa=['man','chimpanzee','mouse','hen','zebrafish','octopus']; xs=[1,2.6,4.2,5.8,7.4,9.6]
for x,t in zip(xs,taxa): ax.text(x,9.6,t,ha='center',fontsize=8.8,color=ink,style='italic')
def br(x1,x2,y,ytop1,ytop2):
    ax.plot([x1,x1],[ytop1,y],color=ink,lw=1.3); ax.plot([x2,x2],[ytop2,y],color=ink,lw=1.3); ax.plot([x1,x2],[y,y],color=ink,lw=1.3)
br(1,2.6,8.4,9.3,9.3); m1=1.8
br(m1,4.2,7.6,8.4,9.3); m2=3.0
br(m2,5.8,6.8,7.6,9.3); m3=4.4
br(m3,7.4,6.0,6.8,9.3); m4=5.9
br(m4,9.6,5.2,6.0,9.3); ax.plot([7.75,7.75],[5.2,4.8],color=ink,lw=1.3)
for (x,y,l) in [(m1,8.4,'1'),(m2,7.6,'2'),(m3,6.8,'3'),(m4,6.0,'4'),(7.75,5.2,'5')]:
    ax.plot(x,y,'o',color=rust,ms=6); ax.text(x+0.15,y-0.35,l,fontsize=8,color=rust)
# nested boxes below
boxes=[(0.4,0.3,10.6,4.0,'5  animals: all six'),(0.6,0.55,8.0,3.25,'4  vertebrates'),(0.8,0.8,6.0,2.5,'3  amniotes'),
       (1.0,1.05,4.2,1.75,'2  mammals'),(1.2,1.3,2.4,1.0,'1  man + chimpanzee')]
for (x,y,w,h,l) in boxes:
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02',fc='none',ec=ink,lw=1))
    ax.text(x+0.1,y+h-0.3,l,fontsize=7.8,color=rust)
for x,t in [(1.5,'man'),(2.6,'chimp'),(4.4,'mouse'),(6.0,'hen'),(7.7,'zebrafish'),(9.6,'octopus')]:
    ax.text(x,1.42 if t in('man','chimp') else 1.6,t,fontsize=7.5,ha='center',color=ink)
ax.text(0.4,-0.35,'Each numbered node with all its descendants is a clade. Any two clades are nested or disjoint\n(Lean: clades_nested_or_disjoint). So "animal" is said of "mammal", and so of "man".',fontsize=8.2,color=ink)
# C: hybrid
ax=fig.add_axes([0.52,0.04,0.46,0.39]); ax.set_xlim(0,12); ax.set_ylim(0,10); ax.axis('off')
ax.set_title('C. When lineages join, groups overlap',loc='left',fontsize=10.5,color=ink)
ax.text(2,8.6,'lineage A',ha='center',fontsize=9,style='italic'); ax.text(8,8.6,'lineage B',ha='center',fontsize=9,style='italic')
ax.plot([2,5],[8.2,5.6],color=ink,lw=1.3); ax.plot([8,5],[8.2,5.6],color=ink,lw=1.3); ax.plot([2,2],[8.2,5.6],color=ink,lw=1.3); ax.plot([8,8],[8.2,5.6],color=ink,lw=1.3)
ax.text(5,5.1,'hybrid lineage H',ha='center',fontsize=9,style='italic',color=rust)
ax.add_patch(FancyBboxPatch((0.8,1.2),5.6,2.6,boxstyle='round,pad=0.02',fc='none',ec=ink,lw=1)); ax.text(1.0,3.4,'descendants of A',fontsize=8)
ax.add_patch(FancyBboxPatch((3.6,0.6),5.6,2.6,boxstyle='round,pad=0.02',fc='none',ec=ink,lw=1,ls='--')); ax.text(7.2,0.8,'descendants of B',fontsize=8)
ax.text(5.0,2.2,'H',fontsize=10,color=rust,ha='center')
ax.text(0.3,-0.35,'H descends from both A and B, so the two groups overlap and neither contains the other\n(Lean: hybrid_breaks_nesting). Hybrid species in plants, and gene transfer between\nbacteria, are why the tree is a good model for most animals but not for all of life.',fontsize=8.2,color=ink)
fig.text(0.5,0.985,'Plate III. Classification as genealogy',ha='center',va='top',fontsize=13,color=ink)
fig.text(0.5,0.004,'A: Charles Darwin, On the Origin of Species (1859), the only illustration; photograph by Alexei Kouprianov, Wikimedia Commons File:Darwin_divergence.jpg, public domain.\n'
 'B and C drawn for these lectures (Python/matplotlib); B is a simplified tree for teaching, not a full phylogeny.',ha='center',fontsize=7.6,color=ink)
plt.savefig('../plate-3-classification-as-genealogy.png',dpi=150,facecolor=paper)
