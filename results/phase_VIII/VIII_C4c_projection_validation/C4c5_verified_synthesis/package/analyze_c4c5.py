from pathlib import Path
import json
import platform
import numpy as np
import pandas as pd

I = Path("inputs")
R = Path("results")

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

P = "Na12_FIM"
F = "Na11_Vac11_FIM"
X = "Na11_Vac11_FLIP"

pairs = [
    (P, F, "Extraction_FIM"),
    (P, X, "Extraction_FLIP"),
    (F, X, "Branch_FLIP_minus_FIM")
]

methods = {
    "PDOS": ("occupied", "occupied_spin"),
    "OUTCAR": ("outcar_N", "outcar_M"),
    "XML4": ("XML4_N", "XML4_M"),
    "PROCAR": ("procar_occupied", "procar_spin"),
    "XML3": ("XML3_N", "XML3_M")
}

ligands = [31, 32, 37, 50, 55, 56]

groups = {
    "Mn_candidate_d": [22],
    "Mn_other_d": list(range(23,31)),
    "Fe_all_d": list(range(13,22)),
    "O_ligand_p": ligands,
    "O_other_p": sorted(
        set(range(31,67))-set(ligands)
    ),
    "O_all_p": list(range(31,67))
}

df = pd.read_csv(I/"C4c4B_site_comparison.csv")
mapping = pd.read_csv(I/"atomic_mapping.csv")
precision = pd.read_csv(I/"C4c4B_precision_checks.csv")
previous = pd.read_csv(I/"C4c4B_group_changes.csv")
pdos = pd.read_csv(I/"C4b_differences.csv")
errors = pd.read_csv(I/"C4c4B_error_statistics.csv")

require(len(df) == 162, "Site count mismatch")
require(len(mapping) == 195, "Mapping count mismatch")
require(len(previous) == 18, "Group comparison mismatch")
require(len(precision) == 3, "Precision system mismatch")
require(len(errors) == 9, "Error statistics mismatch")

require(
    set(df.system) == {P,F,X},
    "Unexpected systems"
)

require(
    not df.duplicated(["system","parent_id"]).any(),
    "Duplicate site records"
)

for nc, mc in methods.values():
    require(
        np.isfinite(df[[nc,mc]].to_numpy()).all(),
        "Nonfinite occupation or spin"
    )

tables = {}

for system in [P,F,X]:

    t = df[df.system == system].set_index(
        "parent_id"
    ).sort_index()

    require(
        set(t.index) == set(range(13,67)),
        f"Site mismatch {system}"
    )

    tables[system] = t

print("\n========== ARCHIVED MAPPING VALIDATION ==========")

for a,z,label in pairs:

    m = mapping[
        (mapping.reference == a) &
        (mapping.target == z) &
        (mapping.element != "Na")
    ].copy()

    require(len(m) == 54, f"Mapping rows {label}")

    require(
        m.reference_atom.is_unique and
        m.target_atom.is_unique,
        f"Non-unique mapping {label}"
    )

    lookup = m.set_index("reference_atom")

    for pid in range(13,67):

        left = tables[a].loc[pid]
        right = tables[z].loc[pid]

        r = lookup.loc[int(left.atom)]

        require(
            int(r.target_atom) == int(right.atom),
            f"Atom mapping mismatch {label} {pid}"
        )

        require(
            r.element == left.element == right.element,
            f"Element mismatch {label} {pid}"
        )

    print(label, "54/54 mapped sites PASS")

sites = []
group_rows = []
rank_rows = []
loc_rows = []

for a,z,label in pairs:

    left = tables[a]
    right = tables[z]

    for method,(nc,mc) in methods.items():

        dn = right[nc]-left[nc]
        dm = right[mc]-left[mc]
        dabs = right[mc].abs()-left[mc].abs()

        for pid in dn.index:

            sites.append({
                "comparison":label,
                "method":method,
                "parent_id":int(pid),
                "reference_atom":int(left.loc[pid,"atom"]),
                "target_atom":int(right.loc[pid,"atom"]),
                "element":left.loc[pid,"element"],
                "orbital":left.loc[pid,"orbital"],
                "ligand":pid in ligands,
                "delta_N":dn.loc[pid],
                "delta_M":dm.loc[pid],
                "delta_abs_M":dabs.loc[pid]
            })

        for group,ids in groups.items():

            old = previous[
                (previous.comparison == label) &
                (previous.group == group)
            ]

            require(len(old) == 1, "Missing previous group")

            nsum = dn.loc[ids].sum()
            msum = dm.loc[ids].sum()

            require(
                abs(nsum-old.iloc[0][method+"_dN"]) < 1e-7,
                f"Occupation reproduction failed {label} {group}"
            )

            require(
                abs(msum-old.iloc[0][method+"_dM"]) < 1e-7,
                f"Spin reproduction failed {label} {group}"
            )

            group_rows.append({
                "comparison":label,
                "method":method,
                "group":group,
                "sites":len(ids),
                "delta_N":nsum,
                "delta_M":msum,
                "sum_abs_delta_N":dn.loc[ids].abs().sum(),
                "sum_abs_delta_M":dm.loc[ids].abs().sum(),
                "mean_abs_delta_N":dn.loc[ids].abs().mean()
            })

        oxygen = dn.loc[31:66]
        local = oxygen.loc[ligands]
        others = oxygen.drop(index=ligands)

        denominator = oxygen.abs().sum()

        require(denominator > 0,
                "Zero oxygen response")

        loc_rows.append({
            "comparison":label,
            "method":method,
            "ligand_net":local.sum(),
            "other_net":others.sum(),
            "oxygen_net":oxygen.sum(),
            "negative_ligands":int((local < 0).sum()),
            "absolute_fraction":
                local.abs().sum()/denominator,
            "enrichment":
                local.abs().mean()/others.abs().mean()
                if others.abs().mean() > 0 else np.nan,
            "top6_overlap":
                len(set(oxygen.abs().nlargest(6).index)
                    & set(ligands)),
            "strongest_ligand_parent_id":
                int(local.idxmin()),
            "net_fraction":
                local.sum()/oxygen.sum()
                if abs(oxygen.sum()) > 1e-12 else np.nan
        })

        if a == P:

            mn = dn.loc[22:30]
            mm = dabs.loc[22:30]

            rank_rows.append({
                "comparison":label,
                "method":method,
                "target_delta_N":mn.loc[22],
                "target_delta_abs_M":mm.loc[22],
                "occupation_rank":
                    int(mn.rank(method="min").loc[22]),
                "spin_rank":
                    int(mm.rank(method="min").loc[22]),
                "other_Mn_mean_delta_N":
                    mn.drop(22).mean(),
                "occupation_separation":
                    mn.drop(22).min()-mn.loc[22],
                "spin_separation":
                    mm.drop(22).min()-mm.loc[22]
            })

site = pd.DataFrame(sites)
group = pd.DataFrame(group_rows)
ranking = pd.DataFrame(rank_rows)
loc = pd.DataFrame(loc_rows)

require(len(site) == 810, "Site synthesis mismatch")
require(len(group) == 90, "Group synthesis mismatch")
require(len(ranking) == 10, "Ranking mismatch")
require(len(loc) == 15, "Localization mismatch")

print("\n========== Mn SITE SELECTIVITY ==========")

print(ranking.round(7).to_string(index=False))

print("\n========== OXYGEN LOCALIZATION ==========")

print(loc[[
    "comparison","method","ligand_net",
    "absolute_fraction","enrichment",
    "negative_ligands","top6_overlap",
    "strongest_ligand_parent_id"
]].round(7).to_string(index=False))

print("\n========== METHOD COMPARISON ==========")

method_table = group.pivot(
    index=["comparison","group"],
    columns="method",
    values="delta_N"
).reset_index()

simpson_rows = []

for a,z,label in pairs:

    for group_name in groups:

        for integration in ["trap","simpson"]:

            g = pdos[
                (pdos.reference == a) &
                (pdos.target == z) &
                (pdos.group == group_name) &
                (pdos.window == "full_midgap") &
                (pdos.method == integration)
            ]

            require(
                len(g) == 1,
                f"Missing PDOS reference {label} {group_name}"
            )

            value = float(g.delta_weight.iloc[0])

            if integration == "trap":

                v = method_table[
                    (method_table.comparison == label) &
                    (method_table.group == group_name)
                ].PDOS.iloc[0]

                require(
                    abs(value-v) < 1e-7,
                    "PDOS trapezoidal consistency failure"
                )

            else:

                simpson_rows.append({
                    "comparison":label,
                    "group":group_name,
                    "Simpson":value
                })

method_table = method_table.merge(
    pd.DataFrame(simpson_rows),
    on=["comparison","group"],
    validate="one_to_one"
)

primary = ["PDOS","Simpson","OUTCAR","XML4"]

method_table["primary_min"] = method_table[primary].min(axis=1)
method_table["primary_max"] = method_table[primary].max(axis=1)

method_table["primary_spread"] = (
    method_table.primary_max-method_table.primary_min
)

method_table["primary_same_nonzero_sign"] = (
    (method_table.primary_min > 0) |
    (method_table.primary_max < 0)
)

method_table["XML4_minus_PDOS"] = (
    method_table.XML4-method_table.PDOS
)

print(method_table[[
    "comparison","group","PDOS","Simpson",
    "OUTCAR","XML4","PROCAR",
    "primary_spread","primary_same_nonzero_sign"
]].round(7).to_string(index=False))

print("\n========== PRECISION SENSITIVITY ==========")

precision["PROCAR_abs_error"] = (
    precision.PROCAR-precision.OUTCAR
).abs()

precision["XML4_abs_error"] = (
    precision.XML4-precision.OUTCAR
).abs()

require(
    (precision.PROCAR_abs_error > 0).all(),
    "Zero PROCAR discrepancy"
)

precision["error_reduction_percent"] = 100*(
    1-precision.XML4_abs_error/
    precision.PROCAR_abs_error
)

print(precision[[
    "system","OUTCAR","XML4","XML3","PROCAR",
    "error_reduction_percent"
]].round(6).to_string(index=False))

print("\n========== MAGNETIC BRANCH RESPONSE ==========")

branch = group[
    group.comparison == "Branch_FLIP_minus_FIM"
].copy()

print(branch[
    branch.method.isin(["PDOS","XML4","OUTCAR"])
][[
    "method","group","delta_N","delta_M",
    "sum_abs_delta_N","sum_abs_delta_M"
]].round(7).to_string(index=False))

xml_branch = branch[
    branch.method == "XML4"
].set_index("group")

outside = (
    xml_branch.loc["O_other_p","sum_abs_delta_M"] /
    xml_branch.loc["O_all_p","sum_abs_delta_M"]
)

print("XML4 outside-shell oxygen spin fraction:",
      round(outside,8))

print("\n========== CROSS-METHOD CHECKS ==========")

extract_rank = ranking[
    ranking.method.isin(["PDOS","OUTCAR","XML4","PROCAR"])
]

extract_loc = loc[
    (loc.comparison != "Branch_FLIP_minus_FIM") &
    loc.method.isin(["PDOS","OUTCAR","XML4","PROCAR"])
]

checks = {
    "mapping_verified": True,
    "site_records": int(len(site)),
    "group_records": int(len(group)),
    "Mn_occupation_rank_one":
        bool((extract_rank.occupation_rank == 1).all()),
    "Mn_spin_rank_one":
        bool((extract_rank.spin_rank == 1).all()),
    "all_six_ligands_negative":
        bool((extract_loc.negative_ligands == 6).all()),
    "all_shell_enrichments_above_one":
        bool((extract_loc.enrichment > 1).all()),
    "XML4_closer_than_PROCAR_to_OUTCAR_total":
        bool((
            precision.XML4_abs_error <
            precision.PROCAR_abs_error
        ).all()),
    "XML4_outside_shell_O_spin_fraction":
        float(outside),
    "python_version":platform.python_version(),
    "numpy_version":np.__version__,
    "pandas_version":pd.__version__,
    "mapping_source_commit":
        (I/"GITHUB_SOURCE_COMMIT.txt").read_text().strip()
}

print(json.dumps(checks,indent=2))

site.to_csv(R/"C4c5_site_changes.csv",index=False)
group.to_csv(R/"C4c5_group_changes.csv",index=False)
ranking.to_csv(R/"C4c5_Mn_ranking.csv",index=False)
loc.to_csv(R/"C4c5_oxygen_localization.csv",index=False)

method_table.to_csv(
    R/"C4c5_method_sensitivity.csv",index=False
)

precision.to_csv(
    R/"C4c5_projection_precision.csv",index=False
)

branch.to_csv(
    R/"C4c5_magnetic_branch.csv",index=False
)

errors.to_csv(
    R/"C4c5_site_error_statistics.csv",index=False
)

(R/"C4c5_validation.json").write_text(
    json.dumps(checks,indent=2)+"\n"
)

(R/"SCIENTIFIC_LIMITATIONS.md").write_text(
"""# Interpretation limits

- Results apply to the selected Vac11 configuration.
- Projected occupations are incomplete PAW populations.
- Bader populations do not define formal oxidation states.
- Projection methods share the same underlying DFT states.
- Method spreads describe numerical sensitivity.
- Method spreads are not statistical confidence intervals.
- XML4 retains finite projection printing precision.
- XML3 is a controlled rounding experiment.
- Small branch population changes can change sign.
- Net oxygen fractions are sensitive to cancellation.
- Relaxed branches include structural differences.
- Independent oxygen redox remains unconfirmed.
- Quantitative covalency requires bonding analysis.
- Vacancy generality and phase stability remain open.
"""
)

print("\nC4c.5 NUMERICAL SYNTHESIS COMPLETE")
