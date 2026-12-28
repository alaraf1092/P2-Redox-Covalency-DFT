from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

original = Path("package/results")
reproduced = Path("reproduction/results")

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = {
    "C4c5_site_changes.csv": 810,
    "C4c5_group_changes.csv": 90,
    "C4c5_Mn_ranking.csv": 10,
    "C4c5_oxygen_localization.csv": 15,
    "C4c5_method_sensitivity.csv": 18,
    "C4c5_projection_precision.csv": 3,
    "C4c5_magnetic_branch.csv": 30,
    "C4c5_site_error_statistics.csv": 9
}

records = []

original_files = {
    p.name for p in original.iterdir()
    if p.is_file()
}

reproduced_files = {
    p.name for p in reproduced.iterdir()
    if p.is_file()
}

require(
    original_files == reproduced_files,
    "Reproduction file inventory mismatch"
)

require(
    set(expected) ==
    {p.name for p in original.glob("*.csv")},
    "Unexpected CSV inventory"
)

for filename, expected_rows in expected.items():

    f1 = original / filename
    f2 = reproduced / filename

    a = pd.read_csv(f1)
    b = pd.read_csv(f2)

    require(
        len(a) == expected_rows,
        f"Unexpected row count {filename}"
    )

    require(
        a.shape == b.shape,
        f"Shape mismatch {filename}"
    )

    require(
        list(a.columns) == list(b.columns),
        f"Column mismatch {filename}"
    )

    pd.testing.assert_frame_equal(
        a, b,
        check_dtype=True,
        check_exact=False,
        rtol=1e-12,
        atol=1e-12
    )

    numeric = a.select_dtypes(
        include=[np.number]
    ).columns

    maximum = 0.0

    for col in numeric:

        x = a[col].to_numpy(dtype=float)
        y = b[col].to_numpy(dtype=float)

        require(
            not np.isinf(x).any() and
            not np.isinf(y).any(),
            f"Infinite values {filename} {col}"
        )

        finite = np.isfinite(x) & np.isfinite(y)

        if finite.any():
            maximum = max(
                maximum,
                float(np.max(np.abs(x[finite]-y[finite])))
            )

    identical = digest(f1) == digest(f2)

    records.append({
        "file": filename,
        "rows": len(a),
        "columns": len(a.columns),
        "max_abs_numeric_difference": maximum,
        "byte_identical": identical,
        "numerical_validation": "PASS"
    })

    print(
        f"PASS: {filename} | "
        f"rows={len(a)} | "
        f"max_difference={maximum:.3e} | "
        f"byte_identical={identical}"
    )

v1 = json.loads(
    (original/"C4c5_validation.json").read_text()
)

v2 = json.loads(
    (reproduced/"C4c5_validation.json").read_text()
)

require(v1 == v2, "Validation JSON mismatch")

required_checks = [
    "mapping_verified",
    "Mn_occupation_rank_one",
    "Mn_spin_rank_one",
    "all_six_ligands_negative",
    "all_shell_enrichments_above_one",
    "XML4_closer_than_PROCAR_to_OUTCAR_total"
]

for key in required_checks:

    require(
        v2.get(key) is True,
        f"Scientific check failed: {key}"
    )

    print("PASS:", key)

require(
    v2["site_records"] == 810,
    "Site count failed"
)

require(
    v2["group_records"] == 90,
    "Group count failed"
)

require(
    v2["mapping_source_commit"] ==
    "c27fa4983af12d529ef19264c283dd3b6150c0e1",
    "Mapping source commit mismatch"
)

require(
    np.isclose(
        v2["XML4_outside_shell_O_spin_fraction"],
        0.9848928725104652,
        rtol=0,
        atol=1e-12
    ),
    "Oxygen spin fraction mismatch"
)

for filename in [
    "SCIENTIFIC_LIMITATIONS.md",
    "C4c5_validation.json",
    "C4c5_report.txt"
]:

    same = digest(original/filename) == digest(
        reproduced/filename
    )

    print(filename, "byte identical:", same)

    require(same, f"Output mismatch {filename}")

report = pd.DataFrame(records)

report.to_csv(
    "REPRODUCTION_TABLE.csv",
    index=False
)

status = {
    "reproduction": "PASS",
    "csv_files_verified": len(records),
    "csv_byte_identical": int(
        report.byte_identical.sum()
    ),
    "maximum_numeric_difference": float(
        report.max_abs_numeric_difference.max()
    ),
    "site_records": v2["site_records"],
    "group_records": v2["group_records"],
    "mapping_source_commit": v2["mapping_source_commit"],
    "scientific_checks": {
        key: v2[key] for key in required_checks
    },
    "outside_shell_oxygen_spin_fraction":
        v2["XML4_outside_shell_O_spin_fraction"]
}

Path("REPRODUCTION_STATUS.json").write_text(
    json.dumps(status, indent=2)+"\n"
)

print("\n========== REPRODUCTION SUMMARY ==========")
print(json.dumps(status, indent=2))
