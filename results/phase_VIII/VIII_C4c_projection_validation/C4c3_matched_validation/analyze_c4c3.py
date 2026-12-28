import numpy as np
import pandas as pd

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

P = "Na12_FIM"
F = "Na11_Vac11_FIM"
X = "Na11_Vac11_FLIP"

systems = [P, F, X]

pairs = [
    (P, F, "Extraction_FIM"),
    (P, X, "Extraction_FLIP"),
    (F, X, "Branch_FLIP_minus_FIM")
]

ligands = {31, 32, 37, 50, 55, 56}

df = pd.read_csv("C4c_vs_C4a.csv")
b = pd.read_csv("C4b_differences.csv")

require(set(df.system) == set(systems), "System mismatch")

df = df[
    (
        df.element.isin(["Fe", "Mn"]) &
        (df.orbital == "d")
    ) |
    (
        (df.element == "O") &
        (df.orbital == "p")
    )
].copy()

df["parent_id"] = (
    df["atom"] + (df["system"] != P).astype(int)
)

fields = [
    "occupied", "occupied_spin",
    "procar_occupied", "procar_spin"
]

require(
    np.isfinite(df[fields].to_numpy()).all(),
    "Nonfinite input"
)

tables = {}

for system in systems:

    t = df[df.system == system].copy()

    require(len(t) == 54, f"Wrong site count {system}")

    require(
        not t.parent_id.duplicated().any(),
        "Duplicate atom mapping"
    )

    require(
        set(t.parent_id) == set(range(13, 67)),
        "Incomplete atom mapping"
    )

    t = t.set_index("parent_id").sort_index()

    require(
        (t.loc[13:21, "element"] == "Fe").all(),
        "Fe mapping mismatch"
    )

    require(
        (t.loc[22:30, "element"] == "Mn").all(),
        "Mn mapping mismatch"
    )

    require(
        (t.loc[31:66, "element"] == "O").all(),
        "O mapping mismatch"
    )

    tables[system] = t

print("Site count and element-order validation: PASS")
print("Assumed correspondence follows archived C4a convention.")
print("Parent ligand IDs:", sorted(ligands))

groups = {
    "Mn_candidate_d": [22],
    "Mn_other_d": list(range(23, 31)),
    "Fe_all_d": list(range(13, 22)),
    "O_ligand_p": sorted(ligands),
    "O_other_p": sorted(set(range(31, 67)) - ligands),
    "O_all_p": list(range(31, 67))
}

all_sites = []
all_groups = []
rankings = []
localization = []

for ref, target, label in pairs:

    a = tables[ref]
    z = tables[target]

    q = pd.DataFrame(index=a.index)

    q["comparison"] = label
    q["element"] = a["element"]
    q["orbital"] = a["orbital"]

    q["reference_atom"] = a["atom"]
    q["target_atom"] = z["atom"]

    q["ligand"] = q.index.isin(ligands)

    for method, ncol, mcol in [
        ("PDOS", "occupied", "occupied_spin"),
        ("PROCAR", "procar_occupied", "procar_spin")
    ]:

        q[method+"_dN"] = z[ncol] - a[ncol]
        q[method+"_dM"] = z[mcol] - a[mcol]

        q[method+"_dAbsM"] = (
            z[mcol].abs() - a[mcol].abs()
        )

    q["method_difference_N"] = (
        q.PROCAR_dN - q.PDOS_dN
    )

    q["method_difference_M"] = (
        q.PROCAR_dM - q.PDOS_dM
    )

    all_sites.append(q.reset_index())

    print("\n" + "=" * 72)
    print(label)
    print("=" * 72)

    print("\n--- GROUP POPULATION AND SPIN CHANGES ---")

    for group, ids in groups.items():

        u = q.loc[ids]

        row = {
            "comparison": label,
            "group": group,
            "sites": len(ids)
        }

        for method in ["PDOS", "PROCAR"]:

            dn = u[method+"_dN"]
            dm = u[method+"_dM"]

            row[method+"_dN"] = dn.sum()
            row[method+"_dM"] = dm.sum()
            row[method+"_dN_per_site"] = dn.mean()
            row[method+"_sum_abs_dN"] = dn.abs().sum()
            row[method+"_sum_abs_dM"] = dm.abs().sum()

        row["difference_dN"] = (
            row["PROCAR_dN"] - row["PDOS_dN"]
        )

        row["difference_dM"] = (
            row["PROCAR_dM"] - row["PDOS_dM"]
        )

        subset = b[
            (b.reference == ref) &
            (b.target == target) &
            (b.group == group) &
            (b.window == "full_midgap")
        ]

        for method in ["trap", "simpson"]:

            v = subset[subset.method == method]

            require(
                len(v) == 1,
                f"C4b reference mismatch {label} {group} {method}"
            )

            row["C4b_"+method] = float(
                v.delta_weight.iloc[0]
            )

        require(
            abs(row["PDOS_dN"] - row["C4b_trap"]) < 1e-7,
            f"C4a/C4b mismatch {label} {group}"
        )

        row["quadrature_difference"] = abs(
            row["C4b_trap"] - row["C4b_simpson"]
        )

        row["same_sign_all_three"] = (
            np.sign(row["PROCAR_dN"]) ==
            np.sign(row["C4b_trap"]) ==
            np.sign(row["C4b_simpson"])
        )

        all_groups.append(row)

        print(
            f"{group:18s} "
            f"PDOS={row['PDOS_dN']:+.7f} "
            f"Simpson={row['C4b_simpson']:+.7f} "
            f"PROCAR={row['PROCAR_dN']:+.7f} "
            f"dM_PROCAR={row['PROCAR_dM']:+.7f}"
        )

    print("\n--- ALL NINE Mn SITES ---")

    mn = q.loc[22:30].copy()

    print(mn[[
        "PDOS_dN", "PROCAR_dN",
        "PDOS_dAbsM", "PROCAR_dAbsM"
    ]].round(7).to_string())

    if ref == P:

        print("\n--- TARGET Mn22 RANKING ---")

        for method in ["PDOS", "PROCAR"]:

            dn = mn[method+"_dN"]
            dm = mn[method+"_dAbsM"]

            others_n = dn.drop(22)
            others_m = dm.drop(22)

            rank_n = int(dn.rank(method="min").loc[22])
            rank_m = int(dm.rank(method="min").loc[22])

            result = {
                "comparison": label,
                "method": method,
                "target_dN": dn.loc[22],
                "other_mean_dN": others_n.mean(),
                "other_min_dN": others_n.min(),
                "dN_rank": rank_n,
                "target_dAbsM": dm.loc[22],
                "other_mean_dAbsM": others_m.mean(),
                "other_min_dAbsM": others_m.min(),
                "spin_rank": rank_m,
                "dN_separation": others_n.min()-dn.loc[22],
                "spin_separation": others_m.min()-dm.loc[22]
            }

            rankings.append(result)

            print(
                method,
                "occupation-loss rank:", rank_n, "/ 9",
                "absolute-spin-loss rank:", rank_m, "/ 9"
            )

            print(
                "Target dN:", round(dn.loc[22], 8),
                "other mean:", round(others_n.mean(), 8)
            )

    print("\n--- SIX TARGET OXYGEN LIGANDS ---")

    print(q.loc[sorted(ligands), [
        "PDOS_dN", "PROCAR_dN",
        "PDOS_dM", "PROCAR_dM"
    ]].round(7).to_string())

    print("\n--- OXYGEN LOCALIZATION ---")

    oxygen = q.loc[31:66]

    for method in ["PDOS", "PROCAR"]:

        dn = oxygen[method+"_dN"]

        local = dn.loc[sorted(ligands)]
        other = dn.drop(index=sorted(ligands))

        total_abs = dn.abs().sum()
        denominator = other.abs().mean()

        enrichment = (
            local.abs().mean()/denominator
            if denominator > 0 else np.nan
        )

        fraction = (
            local.abs().sum()/total_abs
            if total_abs > 0 else np.nan
        )

        top6 = dn.abs().nlargest(6).index.tolist()

        item = {
            "comparison": label,
            "method": method,
            "ligand_net_dN": local.sum(),
            "other_net_dN": other.sum(),
            "ligand_mean_abs_dN": local.abs().mean(),
            "other_mean_abs_dN": other.abs().mean(),
            "ligand_abs_fraction": fraction,
            "enrichment": enrichment,
            "negative_ligands": int((local < 0).sum()),
            "top6_overlap": len(set(top6) & ligands),
            "top6_parent_ids": " ".join(map(str, top6))
        }

        localization.append(item)

        print(method)
        print(" Ligand net dN:", round(local.sum(), 8))
        print(" Other O net dN:", round(other.sum(), 8))
        print(" Ligand absolute fraction:", round(fraction, 6))
        print(" Per-site enrichment:", round(enrichment, 6))
        print(" Negative ligands:", int((local < 0).sum()), "/ 6")
        print(" Top six overlap:", len(set(top6) & ligands), "/ 6")
        print(" Top six parent O IDs:", top6)

    print("\n--- METHOD AGREEMENT BY ELEMENT ---")

    for element in ["Fe", "Mn", "O"]:

        u = q[q.element == element]

        for quantity in ["dN", "dM"]:

            x = u["PDOS_"+quantity]
            y = u["PROCAR_"+quantity]

            corr = x.corr(y)
            mae = (x-y).abs().mean()

            print(
                element, quantity,
                "Pearson:", round(corr, 6),
                "MAE:", round(mae, 8)
            )

    if ref == F:

        print("\n--- MAGNETIC BRANCH RESPONSE ---")

        for element in ["Fe", "Mn", "O"]:

            u = q[q.element == element]

            for method in ["PDOS", "PROCAR"]:

                dn = u[method+"_dN"]
                dm = u[method+"_dM"]

                print(
                    element, method,
                    "net dN:", round(dn.sum(), 7),
                    "sum |dN|:", round(dn.abs().sum(), 7),
                    "sum |dM|:", round(dm.abs().sum(), 7),
                    "max |dM|:", round(dm.abs().max(), 7)
                )

        print("\n--- Fe SITE RESPONSE ---")

        print(q.loc[13:21, [
            "PDOS_dN", "PROCAR_dN",
            "PDOS_dM", "PROCAR_dM"
        ]].round(7).to_string())

pd.concat(
    all_sites, ignore_index=True
).to_csv("C4c3_site_changes.csv", index=False)

pd.DataFrame(all_groups).to_csv(
    "C4c3_group_changes.csv", index=False
)

pd.DataFrame(rankings).to_csv(
    "C4c3_Mn_rankings.csv", index=False
)

pd.DataFrame(localization).to_csv(
    "C4c3_oxygen_localization.csv", index=False
)

print("\n" + "=" * 72)
print("C4c.3 NUMERICAL ANALYSIS COMPLETE")
print("C4a versus C4b trapezoidal consistency: PASS")
print("Scientific interpretation requires review.")
print("=" * 72)
