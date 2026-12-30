from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl,zipfile,itertools,hashlib
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
root=Path(__file__).resolve().parent
d=root/'data'
out=root/'figures';out.mkdir(exist_ok=True)
for file,h in [('atomic_mapping.csv','7af3f199f32caabd4f16fb489ef990c4c1a558aa00d62acb606bae0b90cdb43d'),('C4c5_site_changes.csv','647ea71eea7017b9112e6bd63c6be944bb43e94d3c5a4cafb8c3b98662560e43')]:
 assert hashlib.sha256((d/file).read_bytes()).hexdigest()==h
a=pd.read_csv(d/'atomic_mapping.csv'); s=pd.read_csv(d/'C4c5_site_changes.csv')
assert len(a)==195 and len(s)==810 and a.is_nearest.all()
b=pd.read_csv(d/'F11_bond_lengths.csv')
ids=b.parent_O_index.values
ex=[a[(a.reference=='Na12_FIM')&(a.target=='Na11_Vac11_'+k)].set_index('reference_atom') for k in ['FIM','FLIP']]
for t in ex:
 assert t.loc[22,'target_atom']==21 and np.array_equal(t.loc[ids,'target_atom'],b.Na11_O_index)
dist=[]
with zipfile.ZipFile(d/'P2_C4d_VESTA_structures.zip') as z:
 for k,r in pd.read_csv(d/'F11_source_provenance.csv').iterrows():
  raw=z.read(r.archive_member);assert hashlib.sha256(raw).hexdigest()==r.sha256
  l=raw.decode().splitlines();cell=np.loadtxt(l[2:5])*float(l[1]);p=np.loadtxt(l[8:8+sum(map(int,l[6].split()))])
  start=r.first_O_global_index;sh=np.array(list(itertools.product([-1,0,1],repeat=3)))
  ds=np.linalg.norm((p[start-1:,None,:]+sh-p[r.Mn_global_index-1])@cell,axis=-1).min(axis=1)
  lig=ids if k==0 else b.Na11_O_index.values
  assert np.array_equal(np.sort(ds.argsort()[:6]+start),lig)
  dist.append(ds[lig-start])
dist=np.array(dist)
assert np.allclose(dist,b.iloc[:,2:5].values.T,rtol=0,atol=6e-9)
rel=dist/dist.mean(1)[:,None]-1
D=np.abs(rel).mean(1);Q=(rel**2).mean(1)
assert np.allclose(D,pd.read_csv(d/'F11_oct_descriptor.csv').distortion_index_dimensionless,atol=6e-9)
print('D, Q reduction %',100*(1-D[1:]/D[0]),100*(1-Q[1:]/Q[0]))
mpl.rcParams.update({'font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#9da9b4','axes.labelcolor':'#22394a','text.color':'#152e40','xtick.color':'#34495a','ytick.color':'#34495a','xtick.major.size':0,'ytick.major.size':0,'pdf.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':True})
colors=['#394961','#007c83','#b54d12']; marks=['o','o','D']
def setup(titles,ratio=(1,1),height=3.55):
 f,ax=plt.subplots(1,2,figsize=(7.5,height),gridspec_kw={'width_ratios':ratio})
 f.subplots_adjust(left=.10,right=.976,bottom=.20,top=.76,wspace=.42)
 for j,(x,t) in enumerate(zip(ax,titles)):
  x.set_title('('+chr(97+j)+')  '+t,loc='left',fontsize=9.6,weight='bold',pad=12);x.set_axisbelow(True);x.grid(axis='y',color='#e1e7eb',lw=.65)
 return f,ax
def save(f,name,labels=None):
 if labels:
  f.legend([Line2D([],[],marker=m,color=c,ls='',ms=5) for c,m in zip(colors[-len(labels):],marks[-len(labels):])],labels,ncol=len(labels),loc='upper center',frameon=False,bbox_to_anchor=(.5,.99))
 for ext in ['png','svg','pdf']: f.savefig(out/(name+'.'+ext),dpi=600)
 plt.close(f)
branches=['Na₁₁ FIM','Na₁₁ FLIP']; names=['Na₁₂ FIM']+branches
f,(x,y)=setup(['Matched Mn–O bonds','Bond-length distortion'],(1.55,1))
for k,row in enumerate(dist):
 x.scatter(np.arange(6)+(k-1)*.19,row,color=colors[k],marker=marks[k],s=21)
x.set(xticks=range(6),xticklabels=['O'+str(i) for i in ids],ylabel='Bond length (Å)',xlabel='Parent oxygen index',ylim=(1.91,2.225))
y.bar(range(3),D*100,color=colors,width=.59)
for k,v in enumerate(D*100):y.text(k,v+.10,f'{v:.3f}',ha='center')
y.set(xticks=range(3),xticklabels=['Parent','FIM','FLIP'],ylabel='Mean absolute relative deviation (%)',ylim=(0,5))
save(f,'F12_MnO6_geometry',names)
f,(x,y)=setup(['Framework electron populations','Oxygen response per atom'],(1,1.14))
for k,t in enumerate(ex):
 sums=t.groupby('element').delta_Bader_e.sum().loc[['Fe','Mn','O']]
 x.bar(np.arange(3)+(k-.5)*.34,sums,width=.32,color=colors[k+1])
 ox=t[t.element=='O']
 for j,group in enumerate([ox.loc[ids],ox.drop(ids)]):
  vals=group.delta_Bader_e.values;center=j+(k-.5)*.38
  y.scatter(center+np.linspace(-.115,.115,len(vals)),vals,s=12,color=colors[k+1],marker=marks[k+1],alpha=.84)
  y.hlines(vals.mean(),center-.15,center+.15,color='#172c3c',lw=1.8)
 print('Bader',sums.to_dict(),t.loc[22,'delta_Bader_e'])
for ax in [x,y]:ax.axhline(0,color='#8794a1',lw=.8)
x.set(xticks=range(3),xticklabels=['Fe (9)','Mn (9)','O (36)'],ylabel='Sum of Bader electron changes (e)',ylim=(-.73,.04))
y.set(xticks=[0,1],xticklabels=['Mn22 shell (6)','Other O (30)'],ylabel='Bader electron change (e)',xlim=(-.5,1.5))
f.text(.5,.046,'Na₁₁ minus Na₁₂     •     Negative values indicate electron loss. Black lines show group means.',ha='center',fontsize=7.6)
save(f,'F13_Bader_populations',branches)
t=a[a.reference=='Na11_Vac11_FIM'].set_index('reference_atom').sort_index()
assert len(t)==65 and (t.target_atom==t.index).all()
f,axs=setup(['Signed local moment','Bader electron population'])
for ax,col,label in zip(axs,['delta_moment_muB','delta_Bader_e'],['Moment change (μB)','Electron change (e)']):
 ax.axhline(0,lw=.7,color='#75889a')
 for e,c,m in zip(['Na','Fe','Mn','O'],['#ab7812','#bb4b14','#724892','#147c85'],['o','D','s','o']):
  g=t[t.element==e];ax.scatter(g.index,g[col],color=c,marker=m,s=12,label=e)
 for i,offset in [(13,(-5,12)),(16,(9,12))]:
  ax.annotate('Fe'+str(i),(i,t.loc[i,col]),xytext=offset,textcoords='offset points',ha='right' if i==13 else 'left',fontsize=7.5,arrowprops={'arrowstyle':'-','color':'#58687a','lw':.6})
 ax.set(xlim=(-1,67),xticks=[1,12,21,30,40,50,60],xlabel='Na₁₁ atom index',ylabel=label)
 ax.margins(y=.12)
f.legend(*axs[0].get_legend_handles_labels(),loc='upper center',ncol=4,frameon=False)
f.text(.52,.033,'Relaxed Vac11 structures     •     FLIP minus FIM',ha='center',fontsize=7.6)
save(f,'F14_branch_response')
f,axs=setup(['Mn d occupation','Absolute Mn d spin projection'])
methods=['PDOS','OUTCAR','XML4','PROCAR','XML3']
for ax,col,lab in zip(axs,['delta_N','delta_abs_M'],['Change in occupied weight (e)','Change in |spin projection| (μB)']):
 for k,branch in enumerate(['FIM','FLIP']):
  sub=s[(s.comparison=='Extraction_'+branch)&(s.element=='Mn')]
  v=sub[sub.parent_id==22].set_index('method').loc[methods,col]
  assert len(v)==5 and np.allclose(v,sub.groupby('method')[col].min().loc[methods])
  ax.scatter(np.arange(5)+(k-.5)*.22,v,color=colors[k+1],marker=marks[k+1],s=26)
 ax.set(xticks=range(5),xticklabels=methods,ylabel=lab,xlim=(-.45,4.45))
 ax.tick_params(axis='x',labelsize=7.1);ax.margins(y=.18)
f.text(.5,.055,'Mn22 → Mn21     •     Na₁₁ minus Na₁₂     •     Both vertical axes show an expanded range.',ha='center',fontsize=7.6)
save(f,'F15_projection_comparison',branches)
