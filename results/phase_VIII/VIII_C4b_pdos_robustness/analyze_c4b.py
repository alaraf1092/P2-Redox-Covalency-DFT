from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import simpson

src = Path(Path("SOURCE_PATH.txt").read_text().strip())

groups = pd.read_csv(src/"C4a_group_integrals.csv")
bands = pd.read_csv(src/"C4a_band_edges.csv")
atoms = pd.read_csv(src/"C4a_atomic_integrals.csv")

systems = [
    "Na12_FIM",
    "Na11_Vac11_FIM",
    "Na11_Vac11_FLIP"
]

pairs = [
    (systems[0],systems[1]),
    (systems[0],systems[2]),
    (systems[1],systems[2])
]

labels = [
    "Mn_candidate_d",
    "Mn_other_d",
    "Fe_all_d",
    "O_ligand_p",
    "O_other_p",
    "O_all_p"
]

numbers = {
    "Mn_candidate_d":1,
    "Mn_other_d":8,
    "Fe_all_d":9,
    "O_ligand_p":6,
    "O_other_p":30,
    "O_all_p":36
}

assert len(groups)==180
assert len(atoms)==162
assert len(bands)==3

assert not groups.duplicated(
    ["system","group","window"]
).any()

assert set(groups.system)==set(systems)

def integral(e,y,lo,hi,method):

    assert lo>=e[0]-1e-8
    assert hi<=e[-1]+1e-8
    assert hi>lo

    mask=(e>lo)&(e<hi)

    x=np.r_[lo,e[mask],hi]

    z=np.r_[
        np.interp(lo,e,y),
        y[mask],
        np.interp(hi,e,y)
    ]

    if method=="trap":
        return float(np.trapezoid(z,x))

    return float(simpson(z,x=x))

rows=[]
electron_checks=[]

for name in systems:

    print("\n"+"="*65)
    print("SYSTEM:",name)
    print("="*65)

    data=np.load(src/(name+"_spectra.npz"))

    e=data["energy"]

    assert np.all(np.diff(e)>0)

    b=bands[bands.system==name].iloc[0]

    v=float(b.VBM)
    c=float(b.CBM)
    ef=float(b.EF)
    mid=float(b.midgap)

    assert v<mid<c

    windows={
        "full_midgap":(e[0],mid),
        "full_EF":(e[0],ef),
        "occupied_8":(v-8,mid),
        "occupied_5":(v-5,mid),
        "occupied_3":(v-3,mid),
        "VB_0.5":(v-0.5,mid),
        "VB_1":(v-1,mid),
        "VB_1.5":(v-1.5,mid),
        "VB_2":(v-2,mid),
        "CB_0.5":(mid,c+0.5),
        "CB_1":(mid,c+1),
        "CB_1.5":(mid,c+1.5),
        "CB_2":(mid,c+2)
    }

    tdos=data["TDOS_up"]+data["TDOS_down"]

    expected=543 if name=="Na12_FIM" else 536

    for method in ["trap","simpson"]:

        n=integral(e,tdos,e[0],mid,method)

        print(
            method,
            "electron count =",round(n,8),
            "residual =",round(n-expected,8)
        )

        electron_checks.append({
            "system":name,
            "method":method,
            "electrons":n,
            "expected":expected,
            "residual":n-expected
        })

    for label in labels:

        up=data[label+"_up"]
        dn=data[label+"_down"]

        assert np.isfinite(up).all()
        assert np.isfinite(dn).all()

        for window,(lo,hi) in windows.items():

            for method in ["trap","simpson"]:

                a=integral(e,up,lo,hi,method)
                bdn=integral(e,dn,lo,hi,method)

                rows.append({
                    "system":name,
                    "group":label,
                    "window":window,
                    "method":method,
                    "up":a,
                    "down":bdn,
                    "weight":a+bdn,
                    "spin":a-bdn,
                    "per_atom":(a+bdn)/numbers[label]
                })

df=pd.DataFrame(rows)

df.to_csv("C4b_integrals.csv",index=False)

pd.DataFrame(electron_checks).to_csv(
    "C4b_electron_checks.csv",index=False
)

idx=df.set_index(
    ["system","group","window","method"]
)

def get(system,group,window,method):
    return idx.loc[(system,group,window,method)]

def ratio(a,b):
    return a/b if abs(b)>1e-10 else np.nan

changes=[]
localization=[]

for first,second in pairs:

    print("\n"+"="*70)
    print(first,"->",second)
    print("="*70)

    for window in df.window.unique():

        for method in ["trap","simpson"]:

            delta={}

            for label in labels:

                a=get(first,label,window,method)
                b=get(second,label,window,method)

                dw=b.weight-a.weight

                delta[label]=dw

                changes.append({
                    "reference":first,
                    "target":second,
                    "group":label,
                    "window":window,
                    "method":method,
                    "delta_weight":dw,
                    "delta_up":b.up-a.up,
                    "delta_down":b.down-a.down,
                    "delta_spin":b.spin-a.spin,
                    "delta_per_atom":dw/numbers[label],
                    "percent_change":100*ratio(dw,a.weight)
                })

            ligand=delta["O_ligand_p"]
            other=delta["O_other_p"]
            total=delta["O_all_p"]

            assert abs(ligand+other-total)<1e-7

            localization.append({
                "reference":first,
                "target":second,
                "window":window,
                "method":method,
                "ligand_delta":ligand,
                "other_delta":other,
                "all_O_delta":total,
                "signed_net_share_pct":
                    100*ratio(ligand,total),
                "same_sign":bool(ligand*other>0),
                "per_atom_magnitude_ratio":
                    ratio(abs(ligand)/6,abs(other)/30)
            })

changes=pd.DataFrame(changes)
loc=pd.DataFrame(localization)

changes.to_csv("C4b_differences.csv",index=False)
loc.to_csv("C4b_localization.csv",index=False)

for first,second in pairs:

    print("\n"+"="*75)
    print("WINDOW SENSITIVITY")
    print(first,"->",second)
    print("="*75)

    selection=changes[
        (changes.reference==first)&
        (changes.target==second)&
        (changes.method=="trap")
    ]

    pivot=selection.pivot(
        index="window",
        columns="group",
        values="delta_weight"
    )

    print(pivot.round(6).to_string())

    print("\n--- SPIN CHANNEL DECOMPOSITION ---")

    print(
        selection[
            selection.window=="full_midgap"
        ][[
            "group","delta_up","delta_down",
            "delta_weight","delta_spin"
        ]].round(7).to_string(index=False)
    )

    print("\n--- OXYGEN LOCALIZATION ---")

    l=loc[
        (loc.reference==first)&
        (loc.target==second)&
        (loc.method=="trap")
    ]

    print(l[[
        "window","ligand_delta","other_delta",
        "all_O_delta","signed_net_share_pct",
        "same_sign","per_atom_magnitude_ratio"
    ]].round(6).to_string(index=False))

print("\n"+"="*75)
print("INTEGRATION METHOD SENSITIVITY")
print("="*75)

compare=changes.pivot(
    index=["reference","target","group","window"],
    columns="method",
    values="delta_weight"
).reset_index()

compare["absolute_method_difference"]=abs(
    compare["trap"]-compare["simpson"]
)

compare["same_sign"]=(
    compare["trap"]*compare["simpson"]>0
)

compare.to_csv(
    "C4b_integration_sensitivity.csv",index=False
)

print("\n--- FULL OCCUPIED WEIGHT ---")

print(
    compare[
        compare.window=="full_midgap"
    ].round(8).to_string(index=False)
)

print("\n--- MAX ABSOLUTE METHOD DIFFERENCE ---")

print(
    compare.groupby("window")[
        "absolute_method_difference"
    ].max().round(8).to_string()
)

print("\n--- SIGN DISAGREEMENTS ---")

disagree=compare[
    (~compare.same_sign)&
    ((compare.trap.abs()+compare.simpson.abs())>1e-8)
]

print(disagree.round(8).to_string(index=False))

print("\n========== C4A REPRODUCTION ==========")

for name in systems:

    for label in labels:

        original=groups[
            (groups.system==name)&
            (groups.group==label)&
            (groups.window=="full_to_midgap")
        ].iloc[0]

        repeat=get(
            name,label,"full_midgap","trap"
        )

        err=abs(original.weight-repeat.weight)

        if err>1e-8:
            raise RuntimeError(
                f"C4a reproduction failure: {name} {label}"
            )

print("PASS: all 18 full occupied C4a integrals reproduced")

print("\n========== NUMERICAL NOTES ==========")
print("Signed shares can exceed 100% when groups compensate.")
print("Do not interpret unstable ratios as redox fractions.")
print("Band-edge windows are referenced independently.")
print("Quadrature agreement does not establish DFT convergence.")
print("C4b numerical analysis complete.")
