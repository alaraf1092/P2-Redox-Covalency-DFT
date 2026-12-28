from pathlib import Path
import hashlib
import re
import numpy as np
import pandas as pd
from lxml import etree

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8*1024**2), b""):
            h.update(block)
    return h.hexdigest()

P = "Na12_FIM"
F = "Na11_Vac11_FIM"
X = "Na11_Vac11_FLIP"

expected = {
    P: (66, 368, 543, 15),
    F: (65, 336, 536, 16),
    X: (65, 336, 536, -4)
}

orbitals = [
    "s", "py", "pz", "px",
    "dxy", "dyz", "dz2", "dxz", "x2-y2"
]

sources = {}

for line in Path("sources.tsv").read_text().splitlines():
    parts = line.strip().split(maxsplit=1)
    if len(parts) == 2 and parts[0] in expected:
        sources[parts[0]] = Path(parts[1])

require(set(sources) == set(expected), "Source mismatch")

reference = pd.read_csv("C4c4A_site_comparison.csv")
xml_hash = pd.read_csv("C4c4A_source_hashes.csv")
pro_hash = pd.read_csv("C4c_source_hashes.csv")
totals_ref = pd.read_csv("C4c4A_projected_totals.csv")

all_atoms = []
all_checks = []
hash_records = []

def procar_states(path, nk, nb, ni):

    weights = np.zeros((2, nk))
    occ = np.zeros((2, nk, nb))
    energies = np.zeros((2, nk, nb))
    seen = np.zeros((2, nk, nb), dtype=bool)

    blocks = 0

    with path.open() as f:

        for line in f:

            t = line.strip()

            if t.startswith("# of k-points"):

                dims = list(map(int, re.findall(r"\d+", t)))

                require(dims == [nk, nb, ni],
                        "PROCAR dimensions mismatch")

            elif t.startswith("k-point"):

                m = re.search(
                    r"k-point\s+(\d+).*?weight\s*=\s*"
                    r"([-+0-9.Ee]+)", t
                )

                require(m is not None, "Invalid k-point")

                spin = blocks // nk
                k = int(m.group(1))-1

                require(spin < 2 and k == blocks % nk,
                        "K-point order mismatch")

                weights[spin, k] = float(m.group(2))
                blocks += 1

            elif t.startswith("band"):

                m = re.search(
                    r"band\s+(\d+).*?energy\s*"
                    r"([-+0-9.Ee]+).*?occ\.\s*"
                    r"([-+0-9.Ee]+)", t
                )

                require(m is not None, "Invalid band header")

                band = int(m.group(1))-1

                require(0 <= band < nb, "Band index error")
                require(not seen[spin, k, band],
                        "Duplicate band")

                energies[spin, k, band] = float(m.group(2))
                occ[spin, k, band] = float(m.group(3))

                seen[spin, k, band] = True

    require(blocks == 2*nk, "Spin block mismatch")
    require(seen.all(), "Missing PROCAR states")
    require(np.isfinite(occ).all(), "Invalid occupations")
    require(np.isfinite(energies).all(), "Invalid energies")

    require(
        np.allclose(weights.sum(axis=1), 1,
                    rtol=0, atol=1e-6),
        "Weight normalization failed"
    )

    require(
        np.min(occ) >= -1e-6 and
        np.max(occ) <= 1.000001,
        "Occupation range failed"
    )

    return weights, occ, energies

def comment_index(element, prefix):

    comment = element.get("comment", "")
    match = re.fullmatch(
        prefix + r"\s*(\d+)", comment.strip()
    )

    require(match is not None,
            f"Unexpected XML comment: {comment}")

    return int(match.group(1))-1

for name, (ni, nb, ne, mag) in expected.items():

    print("\n" + "="*65)
    print(name, flush=True)
    print("="*65)

    directory = sources[name]
    nk = 51

    xml = directory / "vasprun.xml"
    pro = directory / "PROCAR"

    for path, manifest in [
        (xml, xml_hash),
        (pro, pro_hash)
    ]:

        record = manifest[
            (manifest.system == name) &
            (manifest.file == path.name)
        ]

        require(len(record) == 1,
                f"Missing hash for {path.name}")

        sha = digest(path)

        require(
            sha == record.sha256.iloc[0],
            f"Checksum mismatch {path.name}"
        )

        print(path.name, "checksum PASS")

        hash_records.append({
            "system": name,
            "file": path.name,
            "sha256": sha
        })

    weights, occ, energies = procar_states(
        pro, nk, nb, ni
    )

    factors = weights[:, :, None] * occ
    electrons = factors.sum(axis=(1, 2))

    require(abs(electrons.sum()-ne) < 0.001,
            "Electron conservation failed")

    require(abs(electrons[0]-electrons[1]-mag) < 0.001,
            "Magnetization failed")

    print("Spin electron counts:", electrons)

    exact = np.zeros((2, ni, 9))
    rounded = np.zeros((2, ni, 9))

    seen = np.zeros((2, nk, nb), dtype=bool)
    eig_seen = np.zeros((2, nk), dtype=bool)

    max_energy_difference = 0.0
    max_occ_difference = 0.0

    fields_checked = False
    nonzero_count = 0
    total_count = 0
    halfway_count = 0

    context = etree.iterparse(
        str(xml),
        events=("end",),
        tag="set",
        huge_tree=True
    )

    for _, elem in context:

        comment = elem.get("comment", "").strip()

        ancestors = list(elem.iterancestors())

        projected = any(
            a.tag == "projected" for a in ancestors
        )

        eigen = any(
            a.tag == "eigenvalues" for a in ancestors
        )

        if projected and eigen and re.fullmatch(
                r"kpoint\s*\d+", comment):

            spin = comment_index(elem.getparent(), "spin")
            k = comment_index(elem, "kpoint")

            require(0 <= spin < 2 and 0 <= k < nk,
                    "XML eigenvalue index mismatch")

            require(not eig_seen[spin, k],
                    "Duplicate XML eigenvalue block")

            rows = elem.findall("r")

            values = np.fromstring(
                " ".join((r.text or "") for r in rows),
                sep=" "
            )

            require(values.size == 2*nb,
                    "XML eigenvalue dimensions mismatch")

            values = values.reshape(nb, 2)

            de = np.max(
                np.abs(values[:, 0]-energies[spin, k])
            )

            do = np.max(
                np.abs(values[:, 1]-occ[spin, k])
            )

            max_energy_difference = max(
                max_energy_difference, float(de)
            )

            max_occ_difference = max(
                max_occ_difference, float(do)
            )

            eig_seen[spin, k] = True

        elif projected and not eigen and re.fullmatch(
                r"band\s*\d+", comment):

            band = comment_index(elem, "band")
            k = comment_index(elem.getparent(), "kpoint")

            spin = comment_index(
                elem.getparent().getparent(), "spin"
            )

            require(
                0 <= spin < 2 and
                0 <= k < nk and
                0 <= band < nb,
                "Projection index mismatch"
            )

            require(
                not seen[spin, k, band],
                "Duplicate XML projection block"
            )

            if not fields_checked:

                array = next(
                    a for a in ancestors
                    if a.tag == "array"
                )

                fields = [
                    (f.text or "").strip()
                    for f in array.findall("field")
                ]

                require(fields == orbitals,
                        f"Orbital order mismatch {fields}")

                print("XML orbital order: PASS")
                fields_checked = True

            rows = elem.findall("r")

            require(len(rows) == ni,
                    "XML ion count mismatch")

            values = np.fromstring(
                " ".join((r.text or "") for r in rows),
                sep=" "
            )

            require(values.size == ni*9,
                    "XML orbital dimensions mismatch")

            values = values.reshape(ni, 9)

            require(np.isfinite(values).all(),
                    "Nonfinite XML projection")

            factor = factors[spin, k, band]

            exact[spin] += factor * values

            # Controlled decimal reduction.
            # Integer conversion avoids floating point
            # ambiguity for four-decimal input values.
            units = np.rint(values*10000).astype(np.int64)

            require(
                np.max(np.abs(values-units/10000)) < 1e-8,
                "Unexpected XML projection precision"
            )

            reduced = np.rint(units/10.0)/1000.0

            rounded[spin] += factor * reduced

            if factor > 0:

                nonzero_count += int(
                    np.count_nonzero(values)
                )

                total_count += values.size

                halfway_count += int(
                    np.count_nonzero(np.abs(units)%10 == 5)
                )

            seen[spin, k, band] = True

            if band == nb-1 and (k+1) % 10 == 0:
                print(
                    f"Spin {spin+1}, k-point {k+1}/{nk}",
                    flush=True
                )

        elem.clear()

    del context

    require(fields_checked, "No XML orbital fields")
    require(seen.all(), "Missing XML projections")
    require(eig_seen.all(), "Incomplete XML state matching")

    require(max_energy_difference < 0.00011,
            "XML/PROCAR energy mismatch")

    require(max_occ_difference < 0.00011,
            "XML/PROCAR occupation mismatch")

    require(nonzero_count > 0,
            "No nonzero projection data")

    print("Projection blocks:", int(seen.sum()))
    print("Max eigenvalue difference:", max_energy_difference)
    print("Max occupation difference:", max_occ_difference)
    print("Occupied projection entries:", total_count)
    print("Nonzero entries:", nonzero_count)
    print("Three-decimal halfway cases:", halfway_count)

    original = totals_ref[
        totals_ref.system == name
    ].iloc[0]

    print("OUTCAR total:", original.outcar_projected)
    print("XML 4dp total:", exact.sum())
    print("XML reduced 3dp total:", rounded.sum())
    print("Actual PROCAR total:", original.procar_orbital_sum)

    all_checks.append({
        "system": name,
        "N_up": electrons[0],
        "N_down": electrons[1],
        "projection_blocks": int(seen.sum()),
        "max_energy_difference": max_energy_difference,
        "max_occ_difference": max_occ_difference,
        "occupied_entries": total_count,
        "nonzero_entries": nonzero_count,
        "halfway_entries": halfway_count,
        "OUTCAR": original.outcar_projected,
        "XML4": exact.sum(),
        "XML3": rounded.sum(),
        "PROCAR": original.procar_orbital_sum,
        "XML4_minus_OUTCAR":
            exact.sum()-original.outcar_projected,
        "XML3_minus_XML4":
            rounded.sum()-exact.sum(),
        "PROCAR_minus_XML3":
            original.procar_orbital_sum-rounded.sum()
    })

    nna = ni-54

    elements = (
        ["Na"]*nna + ["Fe"]*9 +
        ["Mn"]*9 + ["O"]*36
    )

    for i, element in enumerate(elements):

        for orbital, sl in [
            ("s", slice(0, 1)),
            ("p", slice(1, 4)),
            ("d", slice(4, 9))
        ]:

            u = exact[0, i, sl].sum()
            d = exact[1, i, sl].sum()

            ur = rounded[0, i, sl].sum()
            dr = rounded[1, i, sl].sum()

            all_atoms.append({
                "system": name,
                "atom": i+1,
                "element": element,
                "orbital": orbital,
                "XML4_N": u+d,
                "XML4_M": u-d,
                "XML3_N": ur+dr,
                "XML3_M": ur-dr
            })

    print("SYSTEM VALIDATION: PASS", flush=True)

atoms = pd.DataFrame(all_atoms)
checks = pd.DataFrame(all_checks)

df = reference.merge(
    atoms,
    on=["system", "atom", "element", "orbital"],
    how="left",
    validate="one_to_one"
)

require(len(df) == 162, "Expected 162 matched records")

require(
    np.isfinite(
        df[["XML4_N","XML4_M","XML3_N","XML3_M"]]
        .to_numpy()
    ).all(),
    "Unmatched records"
)

methods = {
    "PDOS": ("occupied", "occupied_spin"),
    "PROCAR": ("procar_occupied", "procar_spin"),
    "XML4": ("XML4_N", "XML4_M"),
    "XML3": ("XML3_N", "XML3_M"),
    "OUTCAR": ("outcar_N", "outcar_M")
}

stats = []

for (name, element), g in df.groupby(
        ["system", "element"]):

    row = {
        "system": name,
        "element": element
    }

    for method, (ncol, mcol) in methods.items():

        dn = g[ncol]-g.outcar_N
        dm = g[mcol]-g.outcar_M

        row[method+"_N_MAE"] = dn.abs().mean()
        row[method+"_M_MAE"] = dm.abs().mean()
        row[method+"_N_bias"] = dn.mean()

    stats.append(row)

stats = pd.DataFrame(stats)

print("\n========== OCCUPATION MAE VS OUTCAR ==========")

print(stats[[
    "system", "element", "PDOS_N_MAE",
    "PROCAR_N_MAE", "XML4_N_MAE", "XML3_N_MAE"
]].round(7).to_string(index=False))

print("\n========== SPIN MAE VS OUTCAR ==========")

print(stats[[
    "system", "element", "PDOS_M_MAE",
    "PROCAR_M_MAE", "XML4_M_MAE", "XML3_M_MAE"
]].round(7).to_string(index=False))

print("\n========== TOTAL PROJECTION AUDIT ==========")

print(checks[[
    "system", "OUTCAR", "XML4", "XML3", "PROCAR",
    "XML4_minus_OUTCAR", "XML3_minus_XML4",
    "PROCAR_minus_XML3"
]].round(7).to_string(index=False))

print("\n========== TARGET Mn ==========")

print(df[df.parent_id == 22][[
    "system", "outcar_N", "occupied",
    "XML4_N", "XML3_N", "procar_occupied",
    "outcar_M", "XML4_M"
]].round(7).to_string(index=False))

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

changes = []

for a, z, label in [
    (P,F,"Extraction_FIM"),
    (P,X,"Extraction_FLIP"),
    (F,X,"Branch_FLIP_minus_FIM")
]:

    left = df[df.system == a].set_index("parent_id")
    right = df[df.system == z].set_index("parent_id")

    print("\n==========", label, "==========")

    for group, ids in groups.items():

        row = {
            "comparison": label,
            "group": group
        }

        for method, (nc, mc) in methods.items():

            dn = right.loc[ids,nc]-left.loc[ids,nc]
            dm = right.loc[ids,mc]-left.loc[ids,mc]

            row[method+"_dN"] = dn.sum()
            row[method+"_dM"] = dm.sum()
            row[method+"_sum_abs_dN"] = dn.abs().sum()
            row[method+"_sum_abs_dM"] = dm.abs().sum()

        changes.append(row)

        print(
            f"{group:18s}",
            f"OUT={row['OUTCAR_dN']:+.6f}",
            f"PDOS={row['PDOS_dN']:+.6f}",
            f"XML4={row['XML4_dN']:+.6f}",
            f"XML3={row['XML3_dN']:+.6f}",
            f"PRO={row['PROCAR_dN']:+.6f}"
        )

    if a == P:

        ids = list(range(22,31))

        dn = (
            right.loc[ids,"XML4_N"] -
            left.loc[ids,"XML4_N"]
        )

        dm = (
            right.loc[ids,"XML4_M"].abs() -
            left.loc[ids,"XML4_M"].abs()
        )

        print("XML4 Mn occupation-loss rank:",
              int(dn.rank(method="min").loc[22]), "/9")

        print("XML4 Mn spin-loss rank:",
              int(dm.rank(method="min").loc[22]), "/9")

        ligand_dn = (
            right.loc[ligands,"XML4_N"] -
            left.loc[ligands,"XML4_N"]
        )

        print("XML4 negative ligands:",
              int((ligand_dn < 0).sum()), "/6")

        print(ligand_dn.round(7).to_string())

atoms.to_csv("C4c4B_XML_atomic.csv", index=False)
df.to_csv("C4c4B_site_comparison.csv", index=False)
checks.to_csv("C4c4B_precision_checks.csv", index=False)
stats.to_csv("C4c4B_error_statistics.csv", index=False)

pd.DataFrame(changes).to_csv(
    "C4c4B_group_changes.csv", index=False
)

pd.DataFrame(hash_records).to_csv(
    "C4c4B_source_hashes.csv", index=False
)

print("\nC4c.4B NUMERICAL ANALYSIS COMPLETE")
print("XML3 uses controlled half-even rounding.")
print("XML4 values retain finite printing precision.")
print("Scientific interpretation pending review.")
