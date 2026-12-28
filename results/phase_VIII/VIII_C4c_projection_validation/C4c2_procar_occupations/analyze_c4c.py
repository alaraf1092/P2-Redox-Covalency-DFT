from pathlib import Path
import hashlib
import re
import numpy as np
import pandas as pd

EXPECTED = {
    "Na12_FIM": (66, 368, 543, 15, 12),
    "Na11_Vac11_FIM": (65, 336, 536, 16, 11),
    "Na11_Vac11_FLIP": (65, 336, 536, -4, 11),
}

ORBITALS = [
    "s", "py", "pz", "px",
    "dxy", "dyz", "dz2", "dxz", "x2-y2"
]

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024**2), b""):
            h.update(block)
    return h.hexdigest()

sources = {}

for line in Path("sources.tsv").read_text().splitlines():
    parts = line.strip().split(maxsplit=1)
    if len(parts) == 2 and parts[0] in EXPECTED:
        require(parts[0] not in sources, "Duplicate source")
        sources[parts[0]] = Path(parts[1])

require(set(sources) == set(EXPECTED), "Source mismatch")

reference = pd.read_csv("C4a_atomic_integrals.csv")

atoms = []
checks = []
hashes = []

for name in EXPECTED:

    directory = sources[name]
    ni, nb, ne, mag, nna = EXPECTED[name]

    print("\n" + "=" * 60)
    print(name, flush=True)
    print(directory)

    for filename in [
        "PROCAR", "POSCAR", "OUTCAR",
        "INCAR", "KPOINTS", "EIGENVAL"
    ]:
        path = directory / filename
        require(path.is_file() and path.stat().st_size > 0,
                f"Missing {path}")

        sha = digest(path)

        hashes.append({
            "system": name,
            "file": filename,
            "sha256": sha,
            "bytes": path.stat().st_size
        })

        if filename == "PROCAR":
            print("PROCAR SHA256:", sha)

            manifest = directory / "OUTPUT_SHA256SUMS"

            if manifest.exists():
                for line in manifest.read_text().splitlines():
                    fields = line.split()
                    if len(fields) == 2 and fields[1].lstrip("*") in (
                        "PROCAR", "./PROCAR"
                    ):
                        require(sha == fields[0],
                                "Historical PROCAR checksum mismatch")
                        print("Historical PROCAR checksum: PASS")

    pos = (directory / "POSCAR").read_text().splitlines()
    species = pos[5].split()
    counts = list(map(int, pos[6].split()))

    require(species == ["Na", "Fe", "Mn", "O"],
            "Unexpected species order")

    require(counts == [nna, 9, 9, 36],
            "Unexpected species counts")

    elements = [
        el for el, count in zip(species, counts)
        for _ in range(count)
    ]

    out = (directory / "OUTCAR").read_text(errors="replace")

    require("EDIFF is reached" in out, "SCF convergence missing")
    require("General timing" in out, "Termination missing")
    require(re.search(r"ISPIN\s*=\s*2\b", out), "ISPIN mismatch")
    require(re.search(r"LORBIT\s*=\s*11\b", out), "LORBIT mismatch")

    nelect = float(re.findall(
        r"NELECT\s*=\s*([0-9.]+)", out
    )[-1])

    require(abs(nelect-ne) < 1e-6, "NELECT mismatch")

    nk = 51

    population = np.zeros((2, ni, 9))
    printed_total = np.zeros((2, ni))

    electrons = np.zeros(2)
    weights = np.zeros((2, nk))
    seen = np.zeros((2, nk, nb), dtype=bool)

    kblocks = 0
    spin = None
    ik = None
    band = None
    current_weight = None
    headers = 0
    max_last_occ = 0.0

    with (directory / "PROCAR").open() as f:

        for line in f:

            t = line.strip()

            if t.startswith("# of k-points"):

                numbers = list(map(int, re.findall(r"\d+", t)))

                require(numbers == [nk, nb, ni],
                        f"Dimension mismatch {numbers}")

                headers += 1

            elif t.startswith("k-point"):

                match = re.search(
                    r"k-point\s+(\d+).*?weight\s*=\s*"
                    r"([-+0-9.Ee]+)", t
                )

                require(match is not None, "Bad k-point header")

                spin = kblocks // nk
                ik = int(match.group(1)) - 1

                require(spin < 2, "Extra spin block")
                require(ik == kblocks % nk, "Unexpected k-point order")

                current_weight = float(match.group(2))

                require(np.isfinite(current_weight)
                        and current_weight >= 0,
                        "Invalid k-point weight")

                weights[spin, ik] = current_weight
                kblocks += 1
                band = None

            elif t.startswith("band"):

                require(spin is not None, "Missing k-point")

                match = re.search(
                    r"band\s+(\d+).*?occ\.\s*"
                    r"([-+0-9.Ee]+)", t
                )

                require(match is not None, "Bad band header")

                band = int(match.group(1)) - 1
                occ = float(match.group(2))

                require(0 <= band < nb, "Bad band index")
                require(-1e-6 <= occ <= 1.000001,
                        "Invalid spin occupation")

                if band == nb - 1:
                    max_last_occ = max(max_last_occ, abs(occ))

            elif t.startswith("ion"):

                require(band is not None, "Missing band")
                require(t.split()[1:] == ORBITALS + ["tot"],
                        f"Unexpected orbital columns {t}")

                require(not seen[spin, ik, band],
                        "Duplicate projection block")

                rows = [next(f) for _ in range(ni)]

                values = np.fromstring(
                    " ".join(rows), sep=" "
                )

                require(values.size == ni * 11,
                        "Malformed projection rows")

                values = values.reshape(ni, 11)

                require(np.array_equal(
                    values[:, 0], np.arange(1, ni+1)
                ), "Ion numbering mismatch")

                require(np.isfinite(values).all(),
                        "Nonfinite projection")

                total_line = next(f).strip()

                while not total_line:
                    total_line = next(f).strip()

                require(total_line.startswith("tot"),
                        "Missing projection total")

                factor = current_weight * occ

                electrons[spin] += factor

                population[spin] += factor * values[:, 1:10]
                printed_total[spin] += factor * values[:, 10]

                seen[spin, ik, band] = True
                band = None

    require(headers in (1, 2), "Invalid header count")
    require(kblocks == 2 * nk, "Incomplete spin channels")
    require(seen.all(), "Missing projection blocks")

    require(np.allclose(
        weights.sum(axis=1), 1, atol=1e-6, rtol=0
    ), "Weight normalization failed")

    require(np.allclose(
        weights[0], weights[1], atol=1e-8, rtol=0
    ), "Spin k-point weights differ")

    require(max_last_occ < 1e-5,
            "Highest band remains occupied")

    ncalc = electrons.sum()
    mcalc = electrons[0] - electrons[1]

    print("Spin-up electrons:", electrons[0])
    print("Spin-down electrons:", electrons[1])
    print("Total electrons:", ncalc)
    print("Magnetization:", mcalc)
    print("Projection blocks:", int(seen.sum()))
    print("Weight sums:", weights.sum(axis=1))
    print("Highest-band occupation:", max_last_occ)

    require(abs(ncalc-ne) < 0.001,
            "Electron conservation failed")

    require(abs(mcalc-mag) < 0.001,
            "Magnetization check failed")

    checks.append({
        "system": name,
        "N_up": electrons[0],
        "N_down": electrons[1],
        "N_total": ncalc,
        "N_expected": ne,
        "N_error": ncalc-ne,
        "M_total": mcalc,
        "M_expected": mag,
        "M_error": mcalc-mag,
        "blocks": int(seen.sum()),
        "max_last_occ": max_last_occ,
        "projected_sum": population.sum(),
        "printed_total_sum": printed_total.sum(),
        "projection_rounding_difference":
            population.sum()-printed_total.sum()
    })

    for i, element in enumerate(elements):

        for orbital, sl in [
            ("s", slice(0, 1)),
            ("p", slice(1, 4)),
            ("d", slice(4, 9))
        ]:

            up = population[0, i, sl].sum()
            down = population[1, i, sl].sum()

            atoms.append({
                "system": name,
                "atom": i+1,
                "element": element,
                "orbital": orbital,
                "up": up,
                "down": down,
                "procar_occupied": up+down,
                "procar_spin": up-down
            })

    print("SYSTEM VALIDATION: PASS", flush=True)

atomic = pd.DataFrame(atoms)
electron = pd.DataFrame(checks)
provenance = pd.DataFrame(hashes)

keys = ["system", "atom", "element", "orbital"]

comparison = reference.merge(
    atomic,
    on=keys,
    how="left",
    validate="one_to_one"
)

require(comparison["procar_occupied"].notna().all(),
        "Unmatched C4a atoms")

comparison["delta_occupied"] = (
    comparison["procar_occupied"] - comparison["occupied"]
)

comparison["delta_spin"] = (
    comparison["procar_spin"] - comparison["occupied_spin"]
)

atomic.to_csv("C4c_atomic_occupations.csv", index=False)
electron.to_csv("C4c_electron_checks.csv", index=False)
provenance.to_csv("C4c_source_hashes.csv", index=False)
comparison.to_csv("C4c_vs_C4a.csv", index=False)

print("\n========== ELECTRON VALIDATION ==========")
print(electron.to_string(index=False))

print("\n========== PROCAR VS PDOS ==========")

summary = comparison.groupby(
    ["system", "element", "orbital"]
).agg(
    sites=("atom", "size"),
    mean_delta_N=("delta_occupied", "mean"),
    max_abs_delta_N=("delta_occupied", lambda x: x.abs().max()),
    mean_delta_M=("delta_spin", "mean"),
    max_abs_delta_M=("delta_spin", lambda x: x.abs().max())
).reset_index()

summary.to_csv("C4c_comparison_summary.csv", index=False)

print(summary.to_string(index=False))

print("\n========== TARGET Mn SITE ==========")

target = comparison[
    (comparison["element"] == "Mn") &
    (comparison["orbital"] == "d") &
    (
        ((comparison["system"] == "Na12_FIM") &
         (comparison["atom"] == 22))
        |
        ((comparison["system"] != "Na12_FIM") &
         (comparison["atom"] == 21))
    )
].copy()

require(len(target) == 3, "Target Mn mapping incomplete")

print(target[[
    "system", "atom", "occupied", "procar_occupied",
    "occupied_spin", "procar_spin",
    "delta_occupied", "delta_spin"
]].to_string(index=False))

target.to_csv("C4c_target_Mn.csv", index=False)

parent = target.set_index("system").loc["Na12_FIM"]

print("\n========== TARGET Mn EXTRACTION CHANGE ==========")

for name in ["Na11_Vac11_FIM", "Na11_Vac11_FLIP"]:

    child = target.set_index("system").loc[name]

    print(name)

    print("PDOS delta d occupation:",
          child["occupied"] - parent["occupied"])

    print("PROCAR delta d occupation:",
          child["procar_occupied"] - parent["procar_occupied"])

    print("PDOS delta absolute spin:",
          abs(child["occupied_spin"]) -
          abs(parent["occupied_spin"]))

    print("PROCAR delta absolute spin:",
          abs(child["procar_spin"]) -
          abs(parent["procar_spin"]))

print("\nC4c.2 EXTRACTION AND INTERNAL CHECKS: PASS")
