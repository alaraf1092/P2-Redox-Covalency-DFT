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

<!-- PHASE_VIII_C4C_2026_12_START -->
## Phase VIII-C4c reproduction extension

The occupation and projection validation checkpoint
includes a portable numerical synthesis package with
processed inputs, analysis code, reference tables,
integrity manifests and reproduction verification code.

### Recorded environment

| Component | Version |
|---|---|
| Python | 3.11.17 |
| NumPy | 2.4.6 |
| pandas | 2.3.3 |

### Verified numerical reproduction

| Descriptor | Result |
|---|---:|
| Numerical CSV files verified | 8 |
| Byte-identical CSV files | 8 |
| Maximum numerical difference | 0.0 |
| Site-level comparison records | 810 |
| Group-level comparison records | 90 |

The recorded reproduction was executed from an isolated
directory using archived processed inputs.

The compressed research archive was independently
extracted and verified against the package manifests.

### Reproduction scope

The portable synthesis package verifies the final
numerical analysis. Repeating the upstream projection
extraction requires the corresponding original
electronic structure outputs.

The raw VASP files and licensed pseudopotential
datasets are retained separately.

### Related material

- [C4c reproduction guide](VIII_C4c_projection_validation/REPRODUCIBILITY.md)
- [Verified package](VIII_C4c_projection_validation/C4c5_verified_synthesis/package/README.md)
- [Environment record](VIII_C4c_projection_validation/C4c5_verified_synthesis/package/ENVIRONMENT.txt)
- [Reproduction status](VIII_C4c_projection_validation/C4c5_verified_synthesis/package/REPRODUCTION_STATUS.json)
- [Source path portability](VIII_C4c_projection_validation/provenance/SOURCE_PATH_POLICY.md)
- [Curated data checksums](VIII_C4c_projection_validation/CURATED_DATA_SHA256SUMS)
<!-- PHASE_VIII_C4C_2026_12_END -->

## Phase VIII-C4d figure archive

From [VIII_C4d_figures](VIII_C4d_figures/README.md), run `python verify.py` before rebuilding. The top-level manifest covers 47 files. In a separate working copy, install the recorded dependencies and run `python assemble.py` to regenerate the review PDF and panels from processed inputs. PDF metadata can change between builds. The nested manifests document the original source archives.
