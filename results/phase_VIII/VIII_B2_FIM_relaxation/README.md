# Phase VIII-B2: Relaxed Na12 FIM parent

## Objective

Obtain a tightly converged ionic geometry for the Na12
FIM parent before matched electronic comparisons.

## Calculation

- Composition: Na12Fe9Mn9O36.
- Final recovery run: r3.
- Slurm job: 23008762.
- ENCUT: 900 eV.
- Gamma-centered mesh: 5 x 5 x 4.
- ISIF = 2; fixed-cell ionic relaxation.
- EDIFFG = -0.01 eV/Angstrom.
- Electronic and ionic convergence achieved.

## Results

| Quantity | Value |
|---|---:|
| Ionic steps | 12 |
| Final TOTEN (eV) | -423.30222520 |
| Maximum force (eV/Angstrom) | 0.00882727 |
| Total magnetization (muB) | 15 |

The final force satisfies the specified convergence criterion.

The archived CONTCAR is the input geometry for VIII-B3.

Original recovery notes, job information, input settings,
energy excerpts and checksum manifests are retained.

Raw VASP wavefunctions, charge densities and licensed
pseudopotentials are intentionally excluded.
