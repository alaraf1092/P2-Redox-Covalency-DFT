# Phase VIII-B3: Relaxed-parent static reference

## Objective

Generate a self-consistent electronic reference on the
converged VIII-B2 geometry.

## Calculation

- Slurm job: 23035100.
- Parent geometry: VIII-B2 r3 CONTCAR.
- ENCUT: 900 eV.
- Gamma-centered mesh: 5 x 5 x 4.
- ISPIN = 2.
- IBRION = -1; NSW = 0.
- Restart from the converged parent electronic state.

## Results

| Quantity | Value |
|---|---:|
| TOTEN (eV) | -423.30222521 |
| Total magnetization (muB) | 15 |
| Valence electrons | 543 |
| Electronic SCF iterations | 5 |

The static energy reproduces the preceding relaxation
energy to the reported numerical precision.

The B2 CONTCAR and B3 POSCAR were verified to be
byte-identical. POTCAR and KPOINTS also matched.

This calculation supplies the parent reference for
the matched Bader and PDOS analyses.
