# Phase VIII-C1: Matched Bader population analysis

## Method

Bader partitioning of the valence charge density
was performed using the combined AECCAR0 and
AECCAR2 density as the reference.

The same fine FFT grid and POTCAR were used for
the three selected configurations.

The original Bader job was 23040600.

## Charge conservation

| System | Expected electrons | Residual (e) |
|---|---:|---:|
| Na12 FIM | 543 | -0.000001 |
| Na11 Vac11 FIM | 536 | +0.000004 |
| Na11 Vac11 FLIP | 536 | +0.000005 |

The maximum absolute residual is 5e-6 electrons.

## Archived data

- ACF.dat: atomic Bader populations and volumes.
- AVF.dat and BCF.dat: supplementary Bader outputs.
- POSCAR: geometry corresponding to each partition.
- atomic_moments.csv: final OUTCAR projected moments.
- provenance/: execution logs, source paths and hashes.

The atomic moments are PAW-projected OUTCAR moments,
not Bader-integrated spin populations.

Bader population changes depend on the partitioning
scheme and are not formal oxidation states.

Original source manifests reference raw files retained
on the HPC filesystem but excluded from this repository.
