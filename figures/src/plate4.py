# Plate IV: a ledger of hits and misses, Aristotle and Darwin, with what tested each claim.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9})
paper='#f6f1e4'; ink='#2b2118'
col={'HIT':'#4f7a3a','MISS':'#a0402d','SPLIT':'#b88a2c'}
rows=[
('A','Male octopus has a mating organ on one arm','HA IV.1 524a; V.6 541b','HIT','Vérany & Vogt 1852: the "hectocotylus" is a detachable arm, not a parasite'),
('A','Smooth dogfish embryo tied to the womb by a cord, fed "as in quadrupeds"','HA VI.10 565b','HIT','Steno 1673; Johannes Müller 1842, yolk-sac placenta of Mustelus'),
('A','Male sheat-fish (catfish) guards the spawn 40–50 days','HA VI.14 568b','HIT','Agassiz named the Greek catfish after Aristotle (1856–57)'),
('A','Man, bee, wasp, ant, crane: "social" animals with one common work','HA I.1 488a','HIT','Wilson ledger row 1; ants self-organized (row 7)'),
('A','Eels come from mud, not from eggs','HA VI.16 570a','MISS','No eggs seen was true; spawning found in the Sargasso Sea (J. Schmidt, 1904–1922)'),
('A','The heart, not the brain, is the centre of sensation','PA II.10 656a','MISS','Nerves run to the brain (Herophilus and Erasistratus, 3rd c. BC)'),
('A','Bile is a residue, "not for the sake of anything"','PA IV.2 677a','SPLIT','Pigment is waste (HIT); bile salts digest fat (MISS). Wilson row 15'),
('A','Kinds are eternal: "always a class of men and animals"','GA II.1 731b','MISS','Descent with modification (Origin 1859); the fossil record'),
('D','Inheritance blends the parents\' traits','Origin 1859, ch. IV–V','MISS','Jenkin 1867 (swamping); Mendel 1866, read again 1900; Fisher 1918'),
('D','Pangenesis: "gemmules" from every part gather in the germ','Variation 1868, ch. XXVII','MISS','Galton 1871, blood transfusion in rabbits; Weismann, germ-plasm, 1880s–1892'),
('D','Effects of use and disuse are inherited; "disuse … the main agency" for rudiments','Origin 1859, pp. 134, 454','MISS','Weismann; no mechanism found. Selection and loss of constraint remain'),
('D','Races ranked: the "civilised races" will "exterminate and replace … the savage races"','Descent 1871, I, p. 201','MISS','Most human genetic variation lies within populations (Lewontin 1972)'),
('D','Man attains "a higher eminence … than woman can attain"','Descent 1871, II, p. 327','MISS','His lists measured who was let into schools, posts and studios (inference)'),
('D','Rudiments, classification and distribution explained by descent','Origin 1859, chs. XI–XIII','HIT','Comparative anatomy, embryology, fossils, and since the 1960s molecular trees'),
]
fig=plt.figure(figsize=(15,10)); fig.patch.set_facecolor(paper)
ax=fig.add_axes([0.01,0.05,0.98,0.88]); ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,len(rows)+2)
hdr=['who','claim','where','verdict','what tested it']; xs=[0.5,4.5,44,59,66]
y=len(rows)+1.2
for x,h in zip(xs,hdr): ax.text(x,y,h,fontsize=10,weight='bold',color=ink)
ax.plot([0,100],[y-0.35,y-0.35],color=ink,lw=1)
for i,(w,c,wh,v,t) in enumerate(rows):
    yy=len(rows)-i
    if i==8: ax.plot([0,100],[yy+0.55,yy+0.55],color=ink,lw=1.2,ls='--')
    ax.text(xs[0],yy,'Aristotle' if w=='A' else 'Darwin',fontsize=8.5,color=ink,style='italic',va='center')
    ax.text(xs[1],yy,c,fontsize=8.4,color=ink,va='center',wrap=True)
    ax.text(xs[2],yy,wh,fontsize=8.2,color=ink,va='center')
    ax.text(xs[3],yy,v,fontsize=8.6,color='white',va='center',weight='bold',bbox=dict(boxstyle='round,pad=0.25',fc=col[v],ec='none'))
    ax.text(xs[4],yy,t,fontsize=8.0,color=ink,va='center')
fig.text(0.5,0.975,'Plate IV. A ledger of observations: hits, misses, and what tested them',ha='center',va='top',fontsize=13,color=ink)
fig.text(0.5,0.012,'Drawn for these lectures (Python/matplotlib). Aristotle rows follow E. O. Wilson\'s ledger (wilson-lab/aristotle/ledger.md) and the Aristotle likeness\'s errata; '
 'Darwin rows are quoted and paged in Lecture IV.\nDates of testers are from secondary sources named in Lecture IV; "inference" marks a judgment, not a finding.',ha='center',fontsize=8,color=ink)
plt.savefig('../plate-4-ledger-of-hits-and-misses.png',dpi=150,facecolor=paper)
