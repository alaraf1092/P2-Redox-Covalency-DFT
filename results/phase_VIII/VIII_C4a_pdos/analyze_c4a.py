from pathlib import Path
import numpy as np
import pandas as pd
import re
import hashlib

from pymatgen.io.vasp.outputs import Eigenval

sources = {}

for line in Path("sources.tsv").read_text().splitlines():
    name,path = line.split("\t",1)
    sources[name] = Path(path)

expected = {
    "Na12_FIM":543,
    "Na11_Vac11_FIM":536,
    "Na11_Vac11_FLIP":536
}

assert set(sources)==set(expected)

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1048576),b""):
            h.update(chunk)
    return h.hexdigest()

def integrate(e,y,lo,hi):

    if lo < e[0] or hi > e[-1] or hi <= lo:
        raise ValueError(f"Invalid integration bounds {lo} {hi}")

    mask=(e>lo)&(e<hi)
    x=np.r_[lo,e[mask],hi]

    z=np.r_[
        np.interp(lo,e,y),
        y[mask],
        np.interp(hi,e,y)
    ]

    return float(np.trapezoid(z,x))

def read_dos(d):

    with (d/"DOSCAR").open() as f:

        header=[next(f) for _ in range(6)]

        n=int(header[0].split()[0])

        params=header[5].split()
        nedos=int(float(params[2]))
        ef=float(params[3])

        total=np.array([
            list(map(float,next(f).split()))
            for _ in range(nedos)
        ])

        assert total.shape==(3000,5)
        assert np.isfinite(total).all()

        e=total[:,0]

        assert np.all(np.diff(e)>0)

        blocks=[]

        for i in range(n):

            h=next(f)
            assert h.strip()

            a=np.array([
                list(map(float,next(f).split()))
                for _ in range(nedos)
            ])

            assert a.shape==(nedos,19)
            assert np.isfinite(a).all()
            assert np.allclose(a[:,0],e,atol=1e-7,rtol=0)

            blocks.append(a[:,1:])

    return e,total,np.array(blocks),ef

def band_edges(d):

    ev=Eigenval(str(d/"EIGENVAL"))

    values=np.concatenate([
        a.reshape(-1,2)
        for a in ev.eigenvalues.values()
    ])

    energies=values[:,0]
    occupations=values[:,1]

    assert np.isfinite(values).all()

    occupied=energies[occupations>0.5]
    empty=energies[occupations<=0.5]

    if len(occupied)==0 or len(empty)==0:
        raise RuntimeError("Invalid occupation distribution")

    vbm=float(occupied.max())
    cbm=float(empty.min())

    fractional=int(np.sum(
        (occupations>0.01)&(occupations<0.99)
    ))

    return vbm,cbm,cbm-vbm,fractional

def groups_for(name):

    parent=name=="Na12_FIM"
    shift=0 if parent else 1

    candidate=[22-shift]

    ligands=[
        i-shift for i in [31,32,37,50,55,56]
    ]

    oxygen=list(range(31-shift,67-shift))

    return {
        "Mn_candidate_d":(candidate,"d"),
        "Mn_other_d":(
            list(range(23-shift,31-shift)),"d"
        ),
        "Fe_all_d":(
            list(range(13-shift,22-shift)),"d"
        ),
        "O_ligand_p":(ligands,"p"),
        "O_other_p":(
            [i for i in oxygen if i not in ligands],"p"
        ),
        "O_all_p":(oxygen,"p")
    }

def projection(pdos,ids,orb):

    indices=np.array(ids)-1
    data=pdos[indices]

    if orb=="p":
        up=data[:,:,2:8:2]
        dn=data[:,:,3:8:2]
    elif orb=="d":
        up=data[:,:,8:18:2]
        dn=data[:,:,9:18:2]
    else:
        raise ValueError(orb)

    return (
        up.sum(axis=(0,2)),
        dn.sum(axis=(0,2))
    )

summary=[]
bandrows=[]
atomrows=[]
hashrows=[]
spectra={}

for name,d in sources.items():

    print("\n"+"="*65)
    print(name)
    print("="*65)

    out=(d/"OUTCAR").read_text(errors="replace")

    encut=re.findall(
        r"ENCUT\s*=\s*([\d.]+)\s+eV",out
    )

    nelect=re.findall(
        r"NELECT\s*=\s*([\d.]+)",out
    )

    nkpts=re.findall(
        r"NKPTS\s*=\s*(\d+)",out
    )

    assert encut and float(encut[-1])==900
    assert nelect and float(nelect[-1])==expected[name]
    assert nkpts and int(nkpts[-1])==51

    kp=(d/"KPOINTS").read_text().splitlines()

    assert kp[2].strip().lower().startswith("g")
    assert list(map(int,kp[3].split()))==[5,5,4]
    assert all(float(x)==0 for x in kp[4].split())

    pos=(d/"POSCAR").read_text().splitlines()

    assert pos[5].split()==["Na","Fe","Mn","O"]

    counts=list(map(int,pos[6].split()))

    required=[12,9,9,36] if name=="Na12_FIM" else [11,9,9,36]

    assert counts==required

    print("Effective ENCUT:",encut[-1])
    print("NKPTS:",nkpts[-1])
    print("NELECT:",nelect[-1])
    print("Composition:",counts)

    for f in ["DOSCAR","EIGENVAL","OUTCAR",
              "POSCAR","INCAR","KPOINTS"]:

        hashrows.append({
            "system":name,
            "file":f,
            "sha256":digest(d/f)
        })

    e,total,pdos,ef=read_dos(d)

    assert len(pdos)==sum(counts)

    vbm,cbm,gap,fractional=band_edges(d)

    mid=(vbm+cbm)/2

    print("Fermi energy:",ef)
    print("VBM:",vbm)
    print("CBM:",cbm)
    print("Gap:",gap)
    print("Midgap:",mid)
    print("Fractional states:",fractional)

    if gap<=0:
        raise RuntimeError(
            "Nonpositive gap. Review metallic occupations."
        )

    if fractional:
        print("REVIEW: appreciably fractional states detected")

    print("EF inside gap:",vbm<=ef<=cbm)

    n_int=integrate(
        e,total[:,1]+total[:,2],e[0],mid
    )

    print("Integrated total DOS:",n_int)
    print("Electron-count residual:",n_int-expected[name])

    bandrows.append({
        "system":name,
        "EF":ef,
        "VBM":vbm,
        "CBM":cbm,
        "gap":gap,
        "midgap":mid,
        "fractional_states":fractional,
        "integrated_TDOS":n_int,
        "electron_residual":n_int-expected[name],
        "grid_spacing":np.mean(np.diff(e))
    })

    groups=groups_for(name)

    spec={"energy":e,"E_minus_VBM":e-vbm,
          "E_minus_midgap":e-mid,
          "TDOS_up":total[:,1],
          "TDOS_down":total[:,2]}

    for label,(ids,orb) in groups.items():

        up,dn=projection(pdos,ids,orb)
        both=up+dn

        spec[label+"_up"]=up
        spec[label+"_down"]=dn

        windows={
            "full_to_midgap":(e[0],mid),
            "full_to_EF":(e[0],ef),
            "occupied_8eV":(vbm-8,mid),
            "occupied_5eV":(vbm-5,mid),
            "valence_2eV":(vbm-2,mid),
            "valence_1eV":(vbm-1,mid),
            "valence_0.5eV":(vbm-0.5,mid),
            "conduction_0.5eV":(mid,cbm+0.5),
            "conduction_1eV":(mid,cbm+1),
            "conduction_2eV":(mid,cbm+2)
        }

        for window,(lo,hi) in windows.items():

            a=integrate(e,up,lo,hi)
            b=integrate(e,dn,lo,hi)

            summary.append({
                "system":name,
                "group":label,
                "window":window,
                "atoms":len(ids),
                "lower_eV":lo,
                "upper_eV":hi,
                "up":a,
                "down":b,
                "weight":a+b,
                "per_atom":(a+b)/len(ids),
                "spin":a-b
            })

        print(
            f"{label:20s}",
            "occupied=",
            round(integrate(e,both,e[0],mid),6),
            "VB1=",
            round(integrate(e,both,vbm-1,mid),6),
            "CB1=",
            round(integrate(e,both,mid,cbm+1),6)
        )

    elements=np.repeat(["Na","Fe","Mn","O"],counts)

    for i,el in enumerate(elements,1):

        if el=="Na":
            continue

        orb="p" if el=="O" else "d"

        up,dn=projection(pdos,[i],orb)
        both=up+dn

        atomrows.append({
            "system":name,
            "atom":i,
            "element":el,
            "orbital":orb,
            "occupied":integrate(e,both,e[0],mid),
            "occupied_spin":integrate(e,up-dn,e[0],mid),
            "VB1":integrate(e,both,vbm-1,mid),
            "CB1":integrate(e,both,mid,cbm+1)
        })

    np.savez_compressed(name+"_spectra.npz",**spec)

df=pd.DataFrame(summary)
bands=pd.DataFrame(bandrows)
atoms=pd.DataFrame(atomrows)

df.to_csv("C4a_group_integrals.csv",index=False)
bands.to_csv("C4a_band_edges.csv",index=False)
atoms.to_csv("C4a_atomic_integrals.csv",index=False)

pd.DataFrame(hashrows).to_csv(
    "C4a_source_hashes.csv",index=False
)

pairs=[
    ("Na12_FIM","Na11_Vac11_FIM"),
    ("Na12_FIM","Na11_Vac11_FLIP"),
    ("Na11_Vac11_FIM","Na11_Vac11_FLIP")
]

changes=[]

for first,second in pairs:

    print("\n"+"="*65)
    print(first,"->",second)
    print("="*65)

    a=df[df.system==first].set_index(["group","window"])
    b=df[df.system==second].set_index(["group","window"])

    for key in a.index:

        group,window=key

        row={
            "reference":first,
            "target":second,
            "group":group,
            "window":window,
            "delta_weight":
                b.loc[key,"weight"]-a.loc[key,"weight"],
            "delta_per_atom":
                b.loc[key,"per_atom"]-a.loc[key,"per_atom"],
            "delta_spin":
                b.loc[key,"spin"]-a.loc[key,"spin"]
        }

        changes.append(row)

        if window in [
            "full_to_midgap",
            "full_to_EF",
            "valence_1eV",
            "conduction_1eV"
        ]:
            print(
                f"{group:20s} {window:20s}",
                f"dW={row['delta_weight']:+.6f}",
                f"dW/atom={row['delta_per_atom']:+.6f}",
                f"dSpin={row['delta_spin']:+.6f}"
            )

pd.DataFrame(changes).to_csv(
    "C4a_group_differences.csv",index=False
)

print("\n========== BAND EDGE SUMMARY ==========")
print(bands.to_string(index=False))

print("\n========== CANDIDATE Mn ==========")

for name in sources:

    idx=22 if name=="Na12_FIM" else 21

    print(
        atoms[
            (atoms.system==name)&
            (atoms.atom==idx)
        ].to_string(index=False)
    )

print("\n========== COORDINATED OXYGEN ==========")

for name in sources:

    shift=0 if name=="Na12_FIM" else 1

    ids=[i-shift for i in [31,32,37,50,55,56]]

    print(
        atoms[
            (atoms.system==name)&
            atoms.atom.isin(ids)
        ].to_string(index=False)
    )

print("\nC4a numerical extraction complete.")
print("All energies expressed in eV.")
print("PDOS weights are projector-dependent spectral integrals.")
print("Window integrals are not formal oxidation states.")
