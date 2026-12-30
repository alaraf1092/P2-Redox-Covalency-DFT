from pathlib import Path
import os,glob,hashlib,itertools,shutil
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon,Circle
import numpy as np,pandas as pd,fitz
from scipy.spatial import ConvexHull
os.chdir(Path(__file__).resolve().parent)
dest=Path('panels');dest.mkdir(exist_ok=True)
for root in ['el','q']:
 for line in Path(root,'OUTPUT_SHA256SUMS' if root=='el' else 'SHA256SUMS').read_text().splitlines():
  h,p=line.split(maxsplit=1)
  if p.startswith('data/') or (root=='q' and p.endswith('.pdf')):assert hashlib.sha256(Path(root,p).read_bytes()).hexdigest()==h
navy='#18354b';teal='#027d82';rust='#b34b18';gold='#efb733';purple='#8854b5';orange='#de7639';red='#c93a41';cyan='#009fbc'
cols=[navy,teal,rust]; names=['Na₁₂ FIM','Na₁₁ FIM','Na₁₁ FLIP']
mpl.rcParams.update({'font.size':8,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#a4b2ba','axes.labelcolor':navy,'text.color':navy,'xtick.color':navy,'ytick.color':navy,'xtick.major.size':0,'ytick.major.size':0,'pdf.fonttype':42,'svg.fonttype':'none','path.simplify':False})
def save(f,name):
 f.savefig(dest/(name+'.pdf'));plt.close(f)
def title(ax,t):ax.set_title(t,loc='left',fontsize=9.5,weight='bold',pad=8)
def legend(f,labels,colors,y=.99):
 f.legend([Line2D([],[],ls='',marker='o',color=c,ms=6) for c in colors],labels,ncol=len(labels),loc='upper center',frameon=False,bbox_to_anchor=(.5,y),handletextpad=.3,columnspacing=1.6)
def camera(prefix):
 l=Path(glob.glob('st/'+prefix+'*.vesta')[0]).read_text().splitlines(); i=l.index('SCENE');return np.loadtxt(l[i+1:i+4])[:,:3]
systems=[];sh=np.array(list(itertools.product([-1,0,1],repeat=3)))
for k,r in pd.read_csv('q/data/F11_source_provenance.csv').iterrows():
 file=Path('st',r.system+'.vasp');assert hashlib.sha256(file.read_bytes()).hexdigest()==r.sha256
 l=file.read_text().splitlines();a=np.loadtxt(l[2:5])*float(l[1]); p=np.loadtxt(l[8:8+sum(map(int,l[6].split()))]);systems.append((a,p,r.first_O_global_index-1))
def ligands(sys,i):
 a,p,o=sys
 v=(p[o:,None,:]+sh-p[i])@a
 dist=np.linalg.norm(v,axis=-1); ids=dist.min(1).argsort()[:6];assert (dist<2.32).sum()==6
 return v[ids,dist.argmin(1)[ids]],ids+o+1
def ball(ax,pt,r,c,z=2,edge='white'):
 ax.add_patch(Circle(pt[:2],r,facecolor=c,edgecolor=edge,lw=.42,zorder=z))
def faces(ax,v,c,center,local=False):
 hull=ConvexHull(v)
 for tri,eq in zip(hull.simplices,hull.equations):
  if eq[2]<=0:continue
  rgb=np.array(mpl.colors.to_rgb(c));illum=max(0,eq[:3]@np.array([-.3,.5,.75]))
  color=rgb*(.78+illum*.16)+illum*.13
  ax.add_patch(Polygon((v[tri]+center)[:,:2],fc=color,ec='white' if not local else purple,lw=.35 if not local else .85,alpha=.23 if local else 1,zorder=1 if local else 50+center[2]+v[tri,2].mean()))
def frame(ax):ax.set_aspect('equal');ax.axis('off')
f,axs=plt.subplots(2,2,figsize=(7.5,6.15),gridspec_kw={'height_ratios':[1.45,1]});f.subplots_adjust(left=.06,right=.97,top=.89,bottom=.04,hspace=.26,wspace=.17)
legend(f,['Na','FeO₆','MnO₆','O','Na site 11'],[gold,orange,purple,red,cyan])
for k,ax in enumerate(axs[0]):
 frame(ax); title(ax,['(a)  Layer stacking along c','(b)  Edge-sharing octahedra'][k])
 cam=camera(['F09a_P2_parent_layered_a_axis','F09b'][k]);a,p,o=systems[0];pts=[];ox={}
 for i in range(30):
  for shift in itertools.product([0,1],[0,1],[-1,0,1]):
   q=p[i]+shift
   if not (0<=q[0]<1 and 0<=q[1]<2 and -.15<=q[2]<1.85):continue
   t=q@a@cam.T;pts.append(t)
   if i<12:ball(ax,t,.45,gold,50+t[2],edge='#b4801b')
   else:
    v=ligands(systems[0],i)[0]@cam.T;faces(ax,v,orange if i<21 else purple,t)
    for u in v+t:ox[tuple(u.round(5))]=u;pts.append(u)
 for u in ox.values():ball(ax,u,.175,red,50+u[2]+.15,edge='#a3292e')
 pts=np.array(pts);low=pts.min(0);high=pts.max(0);mid=(high+low)/2
 ax.set_xlim(mid[0]-14,mid[0]+14);ax.set_ylim(mid[1]-13.8,mid[1]+13.8)
 for j,L in enumerate('abc'):
  vec=(a[j]@cam.T)[:2]/np.linalg.norm(a[j])*2.2
  if np.linalg.norm(vec)<.5:continue
  org=mid[:2]+[-14,-10];ax.annotate('',xy=org+vec,xytext=org,annotation_clip=False,arrowprops=dict(arrowstyle='->',lw=.85,color=navy,shrinkA=0,shrinkB=0));ax.text(*(org+vec*1.34),L,ha='center',va='center',fontsize=7)
for k,ax in enumerate(axs[1]):
 frame(ax);title(ax,['(c)  Na₁₂ parent  ·  selected layer','(d)  Na₁₁ FIM  ·  Vac11'][k])
 a,p,o=systems[k];cam=camera(['F10a','F10b'][k]);base=a@cam.T
 def proj(q):return (np.asarray(q)-[.5,.5,.25])@base
 ax.add_patch(Polygon([proj(q)[:2] for q in [[0,-.09,.25],[1,-.09,.25],[1,.91,.25],[0,.91,.25]]],fc='#f7f9fa',ec='#97a9b3',lw=.85))
 sel=np.where((p[:,2]>.18)&(p[:,2]<.32))[0];assert len(sel)==6-k
 for i in sel:
  q=p[i].copy();q[1]=(q[1]+.09)%1-.09
  ball(ax,proj(q),.43,cyan if k==0 and i==10 else gold,edge=navy)
 target=proj(systems[0][1][10])[:2]
 if k: ax.add_patch(Circle(target,.47,fc='white',ec=cyan,lw=1.45,ls='--'))
 ax.annotate(['Na11','Vac11'][k],xy=target+[.46,0],xytext=target+[1.46,0],va='center',color=teal,fontsize=8,weight='bold',arrowprops={'arrowstyle':'-','color':teal})
 ax.set(xlim=(-7.4,7.4),ylim=(-5.28,4.15))
save(f,'M1')
f,axs=plt.subplots(1,3,figsize=(7.5,2.7));f.subplots_adjust(left=.04,right=.96,bottom=.14,top=.82,wspace=.1)
mapping=pd.read_csv('q/data/atomic_mapping.csv')
bonds=pd.read_csv('q/data/F11_bond_lengths.csv')
for k,ax in enumerate(axs):
 frame(ax);title(ax,['(a)  Na₁₂ FIM','(b)  Na₁₁ FIM','(c)  Na₁₁ FLIP'][k])
 v,ids=ligands(systems[k],21-int(k>0));cam=camera('F11'+'abc'[k])
 order=ids.argsort()
 assert np.array_equal(ids[order]+int(k>0),bonds.parent_O_index)
 assert np.allclose(np.linalg.norm(v,axis=1)[order],bonds.iloc[:,2+k],atol=6e-9,rtol=0)
 if k:
  subset=mapping[(mapping.reference=='Na12_FIM') & (mapping.target==['','Na11_Vac11_FIM','Na11_Vac11_FLIP'][k])].set_index('reference_atom')
  assert set(range(1,67))-set(subset.index)=={11}
  assert subset.loc[22,'target_atom']==21 and np.array_equal(subset.loc[bonds.parent_O_index,'target_atom'],ids[order])
 v=v@cam.T;faces(ax,v,purple,np.zeros(3),True)
 for pt,idx in zip(v,ids):
  ax.plot([0,pt[0]],[0,pt[1]],color='#73568b',lw=1.9,ls='-' if pt[2]>0 else '--',zorder=2)
  ball(ax,pt,.135,red,3)
  xy=pt[:2]*(1+.51/np.linalg.norm(pt[:2]));ax.text(*xy,'O'+str(idx+int(k>0)),ha='center',va='center',fontsize=7)
 ball(ax,[0,0],.255,cyan,4);ax.set(xlim=(-2.86,2.86),ylim=(-2.65,2.65))
 ax.text(.5,-.056,'Mean %.4f Å'%np.linalg.norm(v,axis=1).mean(),transform=ax.transAxes,ha='center')
save(f,'local')
el=pd.read_csv('el/data/electronic_summary.csv');bands=pd.read_csv('C4a_band_edges.csv').set_index('system').loc[el.system]
assert np.allclose(bands.gap,el.band_gap_eV,atol=1e-7,rtol=0)
assert np.allclose(bands.CBM-bands.VBM,el.band_gap_eV,atol=1e-7,rtol=0)
spec=[pd.read_csv('el/data/'+name+'_spectra.csv') for name in el.system]
for df in spec:
 assert len(df)==3000 and df.iloc[:,0].is_monotonic_increasing
 assert np.isfinite(df.values).all() and df.iloc[:,1:].min().min()>=-1e-9
 for sp in ('up','down'):
  for group,count in [('ligand_O_p',6),('other_O_p',30),('other_Mn_d',8),('target_Mn_d',1)]:
   assert np.allclose(df[group+'_'+sp]/count,df[group+'_'+sp+'_per_atom'],atol=1e-8)
def spectra(name,groups,titles,window,per,colors,labels):
 f,axs=plt.subplots(3,2,figsize=(7.5,4.85),sharex=True,sharey='col');f.subplots_adjust(top=.81,bottom=.13,left=.14,right=.98,hspace=.14,wspace=.19)
 legend(f,labels,colors)
 for j,gs in enumerate(groups):
  title(axs[0,j],titles[j])
  for i,data in enumerate(spec):
   ax=axs[i,j];e=data.iloc[:,0];sel=e.between(*window)
   ax.axhline(0,c='#9daeb7',lw=.5);ax.axvline(0,ls=':',lw=.8,c='#546777')
   for g,c in gs:
    for spin,sign in [('up',1),('down',-1)]:
     vals=data[g+'_'+spin+('_per_atom' if per else '')]
     ax.plot(e[sel],sign*vals[sel],color=c,lw=.9)
   ax.set_xlim(window);
   if j==0:ax.text(-.155,.5,names[i],transform=ax.transAxes,fontsize=7.5,weight='bold',rotation=90,ha='center',va='center')
  lim=max(abs(x) for x in axs[0,j].get_ylim());axs[0,j].set_ylim(-lim*1.18,lim*1.18)
 f.text(.025,.47,'States per eV per '+('site' if per else 'cell'),rotation=90,va='center',ha='center')
 f.text(.54,.027,'Energy relative to each Fermi level (eV)',ha='center')
 save(f,name)
mn=('target_Mn_d',purple);lig=('ligand_O_p',teal);other=('other_O_p','#c25533')
spectra('M3',[[mn],[lig]],['(a)  Target Mn 3d','(b)  Six coordinating O sites, mean 2p'],(-2,2),True,[purple,teal],['Mn 3d','Ligand O 2p'])
spectra('S1',[[('TDOS',navy)],[('Fe_d',orange),('Mn_d',purple),('O_p',teal)]],['(a)  Total density of states','(b)  Element projections'],(-6,4),False,[navy,orange,purple,teal],['Total','Fe 3d','Mn 3d','O 2p'])
spectra('S2',[[mn],[lig,other]],['(a)  Target Mn 3d','(b)  O 2p by coordination shell'],(-6,4),True,[purple,teal,rust],['Target Mn','Six ligands','Other 30 O'])
spectra('S3',[[lig,other],[('target_Mn_d',purple),('other_Mn_d',rust)]],['(a)  Oxygen sites','(b)  Manganese sites'],(-2,2),True,[teal,purple,rust],['Six ligands','Target Mn','Other sites of same element'])
f,axs=plt.subplots(1,3,figsize=(7.5,2.8));f.subplots_adjust(left=.08,right=.98,top=.75,bottom=.17,wspace=.39);legend(f,names,cols)
for ax,l,v,fmt in zip(axs,['(a)  Gap (eV)','(b)  Electrons per cell','(c)  Spin moment (μB)'],[bands.gap,el.electrons,el.moment_muB],['.3f','.0f','+.0f']):
 title(ax,l);ax.bar(range(3),v,color=cols,width=.65);ax.axhline(0,lw=.6,c=navy)
 ax.set(xticks=range(3),xticklabels=['Parent','FIM','FLIP'],ylim=(min(0,min(v)*2.2),max(v)*1.22))
 for i,val in enumerate(v):ax.annotate(format(val,fmt),(i,val),xytext=(0,3 if val>0 else -11),textcoords='offset points',ha='center')
save(f,'S4')
# Compose the geometry figure with the archived quantitative chart.
from matplotlib.font_manager import findfont,FontProperties
bold=findfont(FontProperties(family='DejaVu Sans',weight='bold'))
normal=findfont(FontProperties(family='DejaVu Sans'))
ink=(.09,.2,.29);accent=(.005,.43,.46);gray=(.32,.39,.45)
def put(page,x,y,s,size=10,heavy=False,color=ink):
 page.insert_text((x,y),s,fontsize=size,fontname='DVbold' if heavy else 'DVnormal',fontfile=bold if heavy else normal,color=color)
def merge():
 out=fitz.open()
 with fitz.open(dest/'local.pdf') as top,fitz.open('q/figures/F12_MnO6_geometry.pdf') as bot:
  a,b=top[0],bot[0]
  labels=[]
  for old,new in [('(a)','(d)'),('(b)','(e)')]:
   r,=b.search_for(old);labels.append((r.x0,r.y1-2.24,new))
   b.add_redact_annot(fitz.Rect(r.x0+.6,r.y0+1,r.x1-.6,r.y1-.8),fill=(1,1,1))
  b.apply_redactions()
  for x,y,s in labels:put(b,x,y,s,9.6,True)
  pg=out.new_page(width=540,height=a.rect.height+b.rect.height)
  pg.show_pdf_page(a.rect,top,0)
  pg.show_pdf_page(fitz.Rect(0,a.rect.height,540,pg.rect.height),bot,0)
 out.save(dest/'M2.pdf',garbage=4,deflate=True);out.close()
 (dest/'local.pdf').unlink()
merge()
for num,panel in [(13,'M4'),(14,'M5'),(15,'S5')]:
 shutil.copyfile(next(Path('q/figures').glob('F%d_*.pdf'%num)),dest/(panel+'.pdf'))
entries=[
('M1','Layer stacking and the selected Na vacancy',
'The Na₁₂Fe₉Mn₉O₃₆ parent is shown along a (a) and obliquely (b) with periodic replicas. Panels (c) and (d) show one Na layer near fractional z = 0.25 in the parent and relaxed Na₁₁ FIM cells. The other Na layer is omitted. Cyan marks parent Na site 11. The dashed ring marks its fractional position in the relaxed cell. The five remaining sites can move on relaxation.'),
('M2','The target MnO₆ octahedron contracts after Na removal',
'Panels (a–c) show Mn22 in the parent and its mapped site Mn21 in both Vac11 branches at the same scale. Oxygen labels use parent atom numbers. Solid bonds point toward the viewer and dashed bonds point away. Panel (d) compares nearest periodic Mn–O distances. Panel (e) shows the mean absolute deviation from the mean bond length divided by that mean, expressed as a percentage. This distortion measure falls by 91.6% in FIM and 91.7% in FLIP.'),
('M3','Mn and ligand states near the Fermi level',
'The target Mn 3d projection (a) and mean O 2p projection over its six ligands (b) are shown per site. Spin-up is plotted above zero and spin-down below. Each calculation uses its own Fermi energy as zero. Within each column the vertical scale is shared. The spectra describe orbital weight and cannot establish a formal oxidation state or an absolute shift of band edges.'),
('M4','Changes in Bader populations across the framework',
'Each point or bar reports the relaxed Na₁₁ value minus the Na₁₂ parent value. Panel (a) sums Bader electron changes by framework element, excluding Na. Panel (b) separates the six ligands of the target Mn from the other 30 O sites. Horizontal offsets separate sites. The group totals depend on the number of sites and on the partition of electron density. They cannot be interpreted as oxygen-redox fractions.'),
('M5','Local spin and electron changes between Vac11 branches',
'Both structures contain 11 Na atoms. Values are FLIP minus FIM using Na₁₁ atom numbers. The largest changes in signed projected local moments (a) occur at Fe13 and Fe16. The Bader population changes (b) are small at these sites. Each branch was relaxed separately, so differences include structural relaxation as well as magnetic reordering.'),
('S1','Total and element-resolved densities of states',
'Panel (a) shows the spin-resolved density of states per simulation cell. Panel (b) sums the indicated orbital projections across each element. These partial projections omit some orbital and interstitial weight. Each spectrum is referenced to its own Fermi level, with spin-up above zero and spin-down below. No extra smoothing was applied.'),
('S2','Target Mn and oxygen spectra over a wider energy range',
'Panel (a) shows the projected Mn 3d spectrum of parent Mn22 and the mapped Mn21 sites. Panel (b) compares the mean O 2p spectra of the six coordinating oxygen atoms and the remaining 30 oxygen atoms. The horizontal range is −6 to +4 eV relative to each Fermi level. Spin-down is drawn below zero. Each column uses one scale across all three structures.'),
('S3','Local and background spectra near the Fermi level',
'Panel (a) compares the six ligand O 2p projections with those of the other 30 oxygen atoms. Panel (b) compares the target Mn 3d projection with those of the other eight Mn atoms. Curves show averages per site for each group. Energies are relative to each calculation’s own Fermi level. Spin-down is drawn below zero.'),
('S4','Band gaps, electron counts and cell spin moments',
'The calculated gaps (a) are the conduction minimum minus the valence maximum on the sampled k-point mesh. The simulated valence electron count (b) includes the Na electrons treated explicitly in the calculation. Removing a neutral Na changes this count by seven. The signed spin moment (c) is a cell total. Neither quantity assigns a local oxidation state.'),
('S5','Sensitivity to the projection method and precision',
'Changes at the mapped target Mn are measured from the parent to each Na₁₁ branch. Panel (a) compares occupied d weight. Panel (b) compares the magnitudes of spin projections before and after extraction. XML4 uses four decimal places and XML3 reduces the same projections to three. All five analyses use the same underlying calculations. The target ranks first in loss among nine Mn sites for both observables, although the magnitudes vary.')]
doc=fitz.open();md=['# P2 Vac11 figure captions','Proposed manuscript and supplementary order. FIM denotes the ferrimagnetic reference. FLIP denotes the branch initialized by reversing Fe13 and Fe16 in the Na₁₁ cell.']
font=fitz.Font(fontfile=normal)
def lines(s,w,size):
 cur=''
 for word in s.split():
  test=(cur+' '+word).strip()
  if font.text_length(test,fontsize=size)>w:
   yield cur;cur=word
  else:cur=test
 yield cur
toc=[]
for n,(key,title_text,cap) in enumerate(entries,1):
 pg=doc.new_page(width=612,height=726)
 kind=('MAIN FIGURE  '+key[1:] if key.startswith('M') else 'SUPPLEMENTARY FIGURE  '+key)
 put(pg,36,35,kind,9,True,accent);put(pg,436,35,'P2   /   VAC11     •     VIII-C4d.9',8.4,True,gray)
 sz=min(17.6,538/fitz.Font(fontfile=bold).text_length(title_text,fontsize=1))
 put(pg,36,70,title_text,sz,True)
 pg.draw_line((36,86),(576,86),color=(.75,.81,.84),width=.65)
 with fitz.open(dest/(key+'.pdf')) as fig:
  h=fig[0].rect.height; y=95+(.23*(450-h))
  pg.show_pdf_page(fitz.Rect(36,y,576,y+h),fig,0)
 pos=y+h+21
 pg.draw_line((36,pos-6),(58,pos-6),color=accent,width=2)
 for l in lines(cap,538,10.4):
  pos+=15;put(pg,36,pos,l,10.4)
 assert pos<671,(key,pos)
 pg.draw_line((36,685),(576,685),color=(.8,.85,.87),width=.55)
 put(pg,36,703,'P2-NaₓFe₀.₅Mn₀.₅O₂     /     Na₁₂ FIM, Na₁₁ FIM and Na₁₁ FLIP     /     Review draft',8.5,False,gray)
 put(pg,548,703,f'{n:02} / 10',8.5,True,gray)
 md.extend(['## '+key+' · '+title_text,cap]);toc.append([1,key+'   '+title_text,n])
doc.set_toc(toc);doc.set_metadata({'title':'P2 Vac11 | Manuscript and supplementary figures','subject':'Phase VIII-C4d.9 | Review draft'})
doc.subset_fonts();doc.save('P2_C4d9_figures.pdf',garbage=4,deflate=True)
doc.close()
Path('CAPTIONS.md').write_text('\n\n'.join(md)+'\n',encoding='utf-8')
