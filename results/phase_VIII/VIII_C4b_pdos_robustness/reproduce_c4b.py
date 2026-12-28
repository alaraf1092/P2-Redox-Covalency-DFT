from pathlib import Path
import subprocess
import tempfile
import shutil
import sys

import numpy as np
import pandas as pd

here = Path(__file__).resolve().parent
source = here.parent / "VIII_C4a_pdos"

assert source.is_dir()

csv_files = [
    "C4b_differences.csv",
    "C4b_electron_checks.csv",
    "C4b_integrals.csv",
    "C4b_integration_sensitivity.csv",
    "C4b_localization.csv",
]

with tempfile.TemporaryDirectory(
    prefix="p2_c4b_reproduction_"
) as tmp:

    work = Path(tmp)

    shutil.copy2(
        here / "analyze_c4b.py",
        work / "analyze_c4b.py"
    )

    (work / "SOURCE_PATH.txt").write_text(
        str(source) + "\n"
    )

    subprocess.run(
        [sys.executable, "-u", "analyze_c4b.py"],
        cwd=work,
        check=True
    )

    print("\n========== ARCHIVE COMPARISON ==========")

    for name in csv_files:

        expected = pd.read_csv(here / name)
        actual = pd.read_csv(work / name)

        assert expected.shape == actual.shape
        assert list(expected.columns) == list(actual.columns)

        for col in expected.columns:

            a = expected[col]
            b = actual[col]

            if pd.api.types.is_numeric_dtype(a):

                np.testing.assert_allclose(
                    a.to_numpy(dtype=float),
                    b.to_numpy(dtype=float),
                    rtol=1e-8,
                    atol=1e-8,
                    equal_nan=True
                )

            else:

                assert a.equals(b), (name, col)

        print("PASS:", name)

print("Portable C4b reproduction complete.")
print("Original archived files unchanged.")
