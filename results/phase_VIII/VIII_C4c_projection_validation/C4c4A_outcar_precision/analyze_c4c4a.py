from pathlib import Path
import hashlib
import re
import numpy as np
import pandas as pd
from lxml import etree

P = "Na12_FIM"
F = "Na11_Vac11_FIM"
X = "Na11_Vac11_FLIP"

systems = {P: 66, F: 65, X: 65}

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8*1024**2), b""):
            h.update(block)
    return h.hexdigest()

sources = {}

for line in Path("sources.tsv").read_text().splitlines():
    parts = line.strip().split(maxsplit=1)
    if len(parts) == 2 and parts[0] in systems:
        sources[parts[0]] = Path(parts[1])

require(set(sources) == set(systems), "Source mismatch")

oldhash = pd.read_csv("C4c_source_hashes.csv")
ref = pd.read_csv("C4c_vs_C4a.csv")
electrons = pd.read_csv("C4c_electron_checks.csv")

records = []
hashes = []
xml_info = []
totals = []

def extract_table(lines, label, n):

    locations = [
        i for i, line in enumerate(lines)
        if line.strip().lower() == label
    ]

    require(len(locations) > 0, f"Missing {label}")

    start = locations[-1]
    data = []
    total = None

    for line in lines[start+1:start+n+20]:

        parts = line.split()

        if not parts:
            continue

        if parts[0].isdigit():

            require(len(parts) == 5,
                    f"Unexpected table format {line}")

            ion = int(parts[0])

            require(ion == len(data)+1,
                    "Nonsequential ion numbering")

            data.append([float(v) for v in parts[1:]])

        elif parts[0].lower() == "tot" and data:

            total = np.array(
                [float(v) for v in parts[1:]]
            )
            break

    result = np.asarray(data)

    require(result.shape == (n, 4),
            f"Incomplete {label} table")

    require(total is not None and len(total) == 4,
            f"Missing {label} total")

    require(np.isfinite(result).all(),
            "Nonfinite OUTCAR values")

    difference = result.sum(axis=0) - total

    require(
        np.max(np.abs(difference)) <= (n+1)*0.00051,
        f"Table total outside rounding tolerance: {label}"
    )

    return result, total, len(locations)

def inspect_xml(path):

    fields = []
    examples = []
    precision = []
    max_precision = None

    context = etree.iterparse(
        str(path),
        events=("end",),
        tag="r",
        huge_tree=True
    )

    for _, elem in context:

        ancestors = list(elem.iterancestors())

        is_projected = any(
            a.tag == "projected" for a in ancestors
        )

        is_eigen = any(
            a.tag == "eigenvalues" for a in ancestors
        )

        if is_projected and not is_eigen:

            array = next(
                (a for a in ancestors if a.tag == "array"),
                None
            )

            if array is None:
                elem.clear()
                continue

            if not fields:
                fields = [
                    (x.text or "").strip()
                    for x in array.findall("field")
                ]

            raw = (elem.text or "").strip()
            tokens = raw.split()

            if len(tokens) >= 9:

                if len(examples) < 5:
                    examples.append(raw)

                for token in tokens:
                    mantissa = re.split("[Ee]", token)[0]

                    if "." in mantissa:
                        precision.append(
                            len(mantissa.split(".")[1])
                        )

                if len(precision) >= 9000:
                    break

        parent = elem.getparent()
        elem.clear()

        if parent is not None:
            while elem.getprevious() is not None:
                del parent[0]

    del context

    if precision:
        max_precision = max(precision)

    return fields, examples, sorted(set(precision)), max_precision

for name, n in systems.items():

    print("\n" + "="*65)
    print(name)
    print("="*65)

    d = sources[name]

    for filename in ["OUTCAR", "POSCAR", "vasprun.xml"]:

        path = d / filename

        require(path.is_file(), f"Missing {path}")

        sha = digest(path)

        hashes.append({
            "system": name,
            "file": filename,
            "sha256": sha,
            "bytes": path.stat().st_size
        })

        previous = oldhash[
            (oldhash.system == name) &
            (oldhash.file == filename)
        ]

        if len(previous):

            require(
                sha == previous.sha256.iloc[0],
                f"Source changed: {name} {filename}"
            )

            print(filename, "previous checksum PASS")

        else:

            print(filename, "current checksum:", sha)

            manifest = d / "OUTPUT_SHA256SUMS"

            if manifest.exists():

                for line in manifest.read_text().splitlines():

                    entry = line.split()

                    if len(entry) != 2:
                        continue

                    listed = entry[1].lstrip("*")

                    if listed in (filename, "./"+filename):

                        require(
                            entry[0] == sha,
                            f"Historical checksum failed {filename}"
                        )

                        print(filename, "historical checksum PASS")

    lines = (d / "OUTCAR").read_text(
        errors="replace"
    ).splitlines()

    charge, charge_total, nc = extract_table(
        lines, "total charge", n
    )

    spin, spin_total, nm = extract_table(
        lines, "magnetization (x)", n
    )

    print("Charge tables:", nc)
    print("Spin tables:", nm)
    print("OUTCAR projected charge:", charge_total)
    print("OUTCAR projected spin:", spin_total)

    pos = (d / "POSCAR").read_text().splitlines()

    elements = pos[5].split()
    counts = list(map(int, pos[6].split()))

    require(
        elements == ["Na", "Fe", "Mn", "O"],
        "Unexpected element ordering"
    )

    require(
        counts == [n-54, 9, 9, 36],
        "Unexpected composition"
    )

    species = [
        el for el, count in zip(elements, counts)
        for _ in range(count)
    ]

    for i, element in enumerate(species):

        for j, orbital in enumerate(["s", "p", "d"]):

            records.append({
                "system": name,
                "atom": i+1,
                "element": element,
                "orbital": orbital,
                "outcar_N": charge[i, j],
                "outcar_M": spin[i, j]
            })

    el = electrons[electrons.system == name].iloc[0]

    totals.append({
        "system": name,
        "outcar_projected": charge_total[3],
        "procar_orbital_sum": el.projected_sum,
        "procar_printed_total": el.printed_total_sum,
        "orbital_minus_outcar":
            el.projected_sum-charge_total[3],
        "printed_minus_outcar":
            el.printed_total_sum-charge_total[3]
    })

    print("\n--- ACTUAL XML ORBITAL PRECISION ---")

    fields, samples, decimals, maximum = inspect_xml(
        d / "vasprun.xml"
    )

    print("Orbital fields:", fields)
    print("Decimal counts:", decimals)

    for sample in samples:
        print(sample)

    if maximum is None:
        print("WARNING: No orbital projection sample recovered")
    elif maximum > 3:
        print("Higher printed precision than PROCAR detected")
    else:
        print("No additional decimal precision detected")

    xml_info.append({
        "system": name,
        "fields": " ".join(fields),
        "decimal_counts": str(decimals),
        "max_decimals": maximum,
        "first_sample": samples[0] if samples else ""
    })

raw = pd.DataFrame(records)

keys = ["system", "atom", "element", "orbital"]

df = ref.merge(
    raw,
    on=keys,
    how="left",
    validate="one_to_one"
)

require(len(df) == 162, "Expected 162 matched records")

require(
    df[["outcar_N", "outcar_M"]].notna().all().all(),
    "Incomplete OUTCAR matching"
)

df["parent_id"] = (
    df.atom + (df.system != P).astype(int)
)

df["PDOS_N_error"] = df.occupied - df.outcar_N
df["PDOS_M_error"] = df.occupied_spin - df.outcar_M

df["PROCAR_N_error"] = df.procar_occupied - df.outcar_N
df["PROCAR_M_error"] = df.procar_spin - df.outcar_M

summary = []

print("\n========== SITE-LEVEL ERROR STATISTICS ==========")

for (name, element, orbital), g in df.groupby(
    ["system", "element", "orbital"]
):

    row = {
        "system": name,
        "element": element,
        "orbital": orbital,
        "sites": len(g)
    }

    for method in ["PDOS", "PROCAR"]:

        for quantity in ["N", "M"]:

            v = g[f"{method}_{quantity}_error"]
            prefix = method + "_" + quantity

            row[prefix+"_mean"] = v.mean()
            row[prefix+"_MAE"] = v.abs().mean()
            row[prefix+"_max"] = v.abs().max()

    summary.append(row)

summary = pd.DataFrame(summary)

print(summary[[
    "system", "element",
    "PDOS_N_MAE", "PDOS_N_max",
    "PROCAR_N_MAE", "PROCAR_N_max",
    "PDOS_M_MAE", "PROCAR_M_MAE"
]].round(7).to_string(index=False))

print("\n========== TOTAL PROJECTED WEIGHTS ==========")

total_df = pd.DataFrame(totals)
print(total_df.round(7).to_string(index=False))

print("\n========== TARGET Mn ==========")

target = df[df.parent_id == 22]

print(target[[
    "system", "atom",
    "outcar_N", "occupied", "procar_occupied",
    "outcar_M", "occupied_spin", "procar_spin"
]].round(7).to_string(index=False))

ligands = [31, 32, 37, 50, 55, 56]

groups = {
    "Mn_candidate_d": [22],
    "Mn_other_d": list(range(23, 31)),
    "Fe_all_d": list(range(13, 22)),
    "O_ligand_p": ligands,
    "O_other_p": sorted(
        set(range(31, 67))-set(ligands)
    ),
    "O_all_p": list(range(31, 67))
}

pairs = [
    (P, F, "Extraction_FIM"),
    (P, X, "Extraction_FLIP"),
    (F, X, "Branch_FLIP_minus_FIM")
]

changes = []

for a, z, label in pairs:

    print("\n" + "="*65)
    print(label)
    print("="*65)

    x = df[df.system == a].set_index("parent_id")
    y = df[df.system == z].set_index("parent_id")

    require(
        set(x.index) == set(y.index) == set(range(13, 67)),
        "Matched site mismatch"
    )

    for group, ids in groups.items():

        row = {
            "comparison": label,
            "group": group,
            "sites": len(ids),
            "OUTCAR_dN_rounding_bound": 0.001*len(ids)
        }

        for method, ncol, mcol in [
            ("OUTCAR", "outcar_N", "outcar_M"),
            ("PDOS", "occupied", "occupied_spin"),
            ("PROCAR", "procar_occupied", "procar_spin")
        ]:

            dn = y.loc[ids, ncol] - x.loc[ids, ncol]
            dm = y.loc[ids, mcol] - x.loc[ids, mcol]

            row[method+"_dN"] = dn.sum()
            row[method+"_dM"] = dm.sum()
            row[method+"_sum_abs_dN"] = dn.abs().sum()
            row[method+"_sum_abs_dM"] = dm.abs().sum()

        changes.append(row)

        print(
            f"{group:18s}",
            f"OUTCAR={row['OUTCAR_dN']:+.6f}",
            f"PDOS={row['PDOS_dN']:+.6f}",
            f"PROCAR={row['PROCAR_dN']:+.6f}",
            f"OUTCAR_dM={row['OUTCAR_dM']:+.6f}"
        )

    if a == P:

        print("\n--- OUTCAR Mn ranking ---")

        ids = list(range(22, 31))

        dn = (
            y.loc[ids, "outcar_N"] -
            x.loc[ids, "outcar_N"]
        )

        dm = (
            y.loc[ids, "outcar_M"].abs() -
            x.loc[ids, "outcar_M"].abs()
        )

        print("Mn22 occupation loss rank:",
              int(dn.rank(method="min").loc[22]), "/9")

        print("Mn22 absolute spin loss rank:",
              int(dm.rank(method="min").loc[22]), "/9")

        print("\n--- OUTCAR ligand response ---")

        ligand_dn = (
            y.loc[ligands, "outcar_N"] -
            x.loc[ligands, "outcar_N"]
        )

        print(ligand_dn.to_string())

        print("Negative ligands:", int((ligand_dn < 0).sum()))
        print("Resolved negative beyond rounding:",
              int((ligand_dn < -0.0010001).sum()))

raw.to_csv("C4c4A_OUTCAR_atomic.csv", index=False)
df.to_csv("C4c4A_site_comparison.csv", index=False)
summary.to_csv("C4c4A_error_statistics.csv", index=False)
total_df.to_csv("C4c4A_projected_totals.csv", index=False)

pd.DataFrame(changes).to_csv(
    "C4c4A_group_changes.csv", index=False
)

pd.DataFrame(xml_info).to_csv(
    "C4c4A_XML_precision.csv", index=False
)

pd.DataFrame(hashes).to_csv(
    "C4c4A_source_hashes.csv", index=False
)

print("\n========== XML PRECISION SUMMARY ==========")

print(pd.DataFrame(xml_info)[[
    "system", "decimal_counts", "max_decimals"
]].to_string(index=False))

print("\nC4c.4A ANALYSIS COMPLETE")
print("Scientific interpretation pending review.")
