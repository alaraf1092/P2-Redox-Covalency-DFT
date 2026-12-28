# Phase VIII reproducibility

## Environment

Python with NumPy, pandas, SciPy and pymatgen.

Use a NumPy version supporting numpy.trapezoid.

Exact package versions from the documentation
environment are recorded separately.

## Integrity checks

Within each checkpoint directory:

    sha256sum -c CURATED_SHA256SUMS

The curated manifests cover distributed files.

Original manifests under provenance refer to the
original HPC calculations. They intentionally include
references to raw files not distributed here.

## Atomic mapping and structural analysis

To avoid changing the archived results, copy the
VIII_C1_bader, VIII_C2_atomic_mapping and
VIII_C3_local_structure directories into a scratch
directory before running:

    python VIII_C2_atomic_mapping/analyze_mapping.py
    python VIII_C3_local_structure/analyze_octahedra.py

The scripts read the curated POSCAR, ACF and projected
atomic moment data.

## PDOS robustness

From the phase_VIII directory:

    python VIII_C4b_pdos_robustness/reproduce_c4b.py

The portable wrapper uses a temporary directory
and compares its generated CSV files against the
archived C4b results.

## Raw calculation reproducibility

The original input files, job scripts and source
manifests are retained where available.

Recreating the full VASP and Bader calculations
requires access to the corresponding licensed
pseudopotentials, VASP installation and Bader tools.

The original C4a extraction script requires raw
electronic-structure outputs retained on Anvil.

POTCAR, WAVECAR, CHGCAR, AECCAR, raw PROCAR,
DOSCAR and vasprun.xml are intentionally excluded.
