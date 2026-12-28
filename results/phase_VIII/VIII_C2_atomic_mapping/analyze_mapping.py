from pathlib import Path
from itertools import product
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from pymatgen.core import Structure

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"VIII_C1_bader"

names=[
    "Na12_FIM",
    "Na11_Vac11_FIM",
    "Na11_Vac11_FLIP"
]

moments=pd.read_csv(SRC/"atomic_moments.csv")

def load(name):

    d=SRC/name

    s=Structure.from_file(d/"POSCAR")

    rows=[]

    for line in (d/"ACF.dat").read_text().splitlines():

        p=line.split()

        if len(p)==7 and p[0].isdigit():
            rows.append(list(map(float,p)))

    a=np.array(rows)

    assert a.shape==(len(s),7)
    assert np.array_equal(
        a[:,0],np.arange(1,len(s)+1)
    )

    m=moments[
        moments.system==name
    ].sort_values("atom")

    assert len(m)==len(s)

    frac=s.frac_coords
    cell=s.lattice.matrix

    elements=np.array([
        str(site.specie) for site in s
    ])

    assert np.array_equal(elements,m.element.to_numpy())

    acf_frac=a[:,1:4]@np.linalg.inv(cell)

    delta=acf_frac-frac
    delta-=np.rint(delta)

    error=np.linalg.norm(delta@cell,axis=1).max()

    assert error<0.001,(name,error)

    expected=543 if name=="Na12_FIM" else 536
    residual=a[:,4].sum()-expected

    assert abs(residual)<0.001

    print(name)
    print("ACF coordinate error:",error)
    print("Bader electron residual:",residual)

    return {
        "structure":s,
        "cell":cell,
        "frac":frac,
        "element":elements,
        "charge":a[:,4],
        "volume":a[:,6],
        "moment":m.moment_muB.to_numpy()
    }

data={name:load(name) for name in names}

shifts=np.array(list(product([-1,0,1],repeat=3)))

def distances(a,b,cell):

    diff=b[None,:,:]-a[:,None,:]

    diff-=np.rint(diff)

    v=(diff[:,:,None,:]+shifts)@cell

    return np.linalg.norm(v,axis=-1).min(axis=-1)

pairs=[
    (names[0],names[1]),
    (names[0],names[2]),
    (names[1],names[2])
]

rows=[]
missing=[]
maps={}

for first,second in pairs:

    a=data[first]
    b=data[second]

    cell=(a["cell"]+b["cell"])/2

    mapping={}

    print("\n",first,"->",second)

    for el in ["Na","Fe","Mn","O"]:

        ai=np.where(a["element"]==el)[0]
        bi=np.where(b["element"]==el)[0]

        d=distances(
            a["frac"][ai],
            b["frac"][bi],
            cell
        )

        ii,jj=linear_sum_assignment(d)

        for i,j in zip(ii,jj):

            p,q=ai[i],bi[j]

            mapping[p]=q

            alternative=np.delete(d[i],j)

            margin=(
                alternative.min()-d[i,j]
                if len(alternative) else np.nan
            )

            rows.append({
                "reference":first,
                "target":second,
                "element":el,
                "reference_atom":p+1,
                "target_atom":q+1,
                "displacement_A":d[i,j],
                "nearest_margin_A":margin,
                "is_nearest":bool(
                    d[i,j]<=d[i].min()+1e-8
                ),
                "delta_Bader_e":
                    b["charge"][q]-a["charge"][p],
                "delta_moment_muB":
                    b["moment"][q]-a["moment"][p],
                "delta_abs_moment_muB":
                    abs(b["moment"][q])-abs(a["moment"][p]),
                "delta_volume_A3":
                    b["volume"][q]-a["volume"][p]
            })

        for i in set(range(len(ai)))-set(ii):

            missing.append({
                "reference":first,
                "target":second,
                "element":el,
                "reference_atom":ai[i]+1
            })

        print(el,"maximum displacement:",d[ii,jj].max())

    maps[(first,second)]=mapping

a,b,c=names

for p,q in maps[(a,b)].items():

    assert maps[(a,c)][p]==maps[(b,c)][q]

print("\nTransitive mapping consistency: PASS")

df=pd.DataFrame(rows)

assert df.is_nearest.all()

df.to_csv(HERE/"atomic_mapping.csv",index=False)

pd.DataFrame(missing).to_csv(
    HERE/"unmatched_atoms.csv",index=False
)

assert len(missing)==2
assert all(
    r["element"]=="Na" and r["reference_atom"]==11
    for r in missing
)

for target in names[1:]:

    assert maps[(names[0],target)][21]==20

summary=df.groupby(
    ["reference","target","element"]
).agg(
    atoms=("reference_atom","size"),
    mean_displacement_A=("displacement_A","mean"),
    max_displacement_A=("displacement_A","max"),
    delta_Bader_e=("delta_Bader_e","sum"),
    delta_moment_muB=("delta_moment_muB","sum")
).reset_index()

summary.to_csv(HERE/"mapping_summary.csv",index=False)

print(summary.to_string(index=False))

print("\nCandidate Mn:")

print(df[
    (df.reference==names[0])&
    (df.reference_atom==22)
].to_string(index=False))

print("\nC2 mapping complete.")
