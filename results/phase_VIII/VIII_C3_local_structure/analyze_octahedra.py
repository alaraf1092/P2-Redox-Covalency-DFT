from pathlib import Path
import numpy as np
import pandas as pd
from pymatgen.core import Structure

HERE=Path(__file__).resolve().parent
BASE=HERE.parent

names=[
    "Na12_FIM",
    "Na11_Vac11_FIM",
    "Na11_Vac11_FLIP"
]

mapping=pd.read_csv(
    BASE/"VIII_C2_atomic_mapping/atomic_mapping.csv"
)

rows=[]
bonds=[]
shells={}

for name in names:

    s=Structure.from_file(
        BASE/"VIII_C1_bader"/name/"POSCAR"
    )

    oxygen=[
        i for i,site in enumerate(s)
        if str(site.specie)=="O"
    ]

    tm=[
        i for i,site in enumerate(s)
        if str(site.specie) in ["Fe","Mn"]
    ]

    for i in tm:

        ds=sorted([
            (s.get_distance(i,j),j)
            for j in oxygen
        ])

        nearest=ds[:6]

        d=np.array([x[0] for x in nearest])

        ids=[x[1]+1 for x in nearest]

        shells[(name,i+1)]=set(ids)

        mean=d.mean()

        rows.append({
            "system":name,
            "atom":i+1,
            "element":str(s[i].specie),
            "mean_bond_A":mean,
            "min_bond_A":d.min(),
            "max_bond_A":d.max(),
            "bond_range_A":np.ptp(d),
            "distortion":np.mean(((d-mean)/mean)**2),
            "seventh_O_distance_A":ds[6][0]
        })

        for rank,(dist,j) in enumerate(nearest,1):

            bonds.append({
                "system":name,
                "TM_atom":i+1,
                "O_atom":j+1,
                "rank":rank,
                "distance_A":dist
            })

df=pd.DataFrame(rows)

df.to_csv(HERE/"octahedral_descriptors.csv",index=False)

pd.DataFrame(bonds).to_csv(
    HERE/"individual_bonds.csv",index=False
)

parent=names[0]
ligands=shells[(parent,22)]

assert ligands=={31,32,37,50,55,56}

localization=[]
changes=[]

for target in names[1:]:

    m=mapping[
        (mapping.reference==parent)&
        (mapping.target==target)
    ]

    lookup=dict(zip(m.reference_atom,m.target_atom))

    child=lookup[22]

    retained={
        lookup[i] for i in ligands
    }&shells[(target,child)]

    assert len(retained)==6

    oxy=m[m.element=="O"].copy()

    oxy["candidate_ligand"]=oxy.reference_atom.isin(
        ligands
    )

    oxy.to_csv(
        HERE/(target+"_oxygen_response.csv"),
        index=False
    )

    ligand=oxy[
        oxy.candidate_ligand
    ].delta_Bader_e.sum()

    total=oxy.delta_Bader_e.sum()

    localization.append({
        "target":target,
        "ligand_delta_Bader_e":ligand,
        "all_O_delta_Bader_e":total,
        "signed_net_share_pct":100*ligand/total,
        "retained_ligands":len(retained)
    })

    for _,r in m[
        m.element.isin(["Fe","Mn"])
    ].iterrows():

        a=df[
            (df.system==parent)&
            (df.atom==r.reference_atom)
        ].iloc[0]

        b=df[
            (df.system==target)&
            (df.atom==r.target_atom)
        ].iloc[0]

        changes.append({
            "target":target,
            "parent_atom":r.reference_atom,
            "child_atom":r.target_atom,
            "element":r.element,
            "delta_mean_bond_A":
                b.mean_bond_A-a.mean_bond_A,
            "delta_distortion":
                b.distortion-a.distortion,
            "distortion_reduction_pct":
                100*(1-b.distortion/a.distortion)
                if a.distortion>1e-12 else np.nan
        })

pd.DataFrame(changes).to_csv(
    HERE/"octahedral_changes.csv",index=False
)

loc=pd.DataFrame(localization)

loc.to_csv(
    HERE/"ligand_localization.csv",index=False
)

print("Candidate MnO6 descriptors:")

print(df[
    ((df.system==parent)&(df.atom==22))|
    ((df.system!=parent)&(df.atom==21))
].to_string(index=False))

print("\nCandidate MnO6 changes:")

ch=pd.DataFrame(changes)

print(ch[
    ch.parent_atom==22
].to_string(index=False))

print("\nOxygen localization:")

print(loc.to_string(index=False))

print("\nC3 structural analysis complete.")
