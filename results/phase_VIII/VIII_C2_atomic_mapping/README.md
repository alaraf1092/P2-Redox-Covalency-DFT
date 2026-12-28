# Phase VIII-C2: Periodic atomic mapping

## Method

Species-resolved Hungarian assignment using periodic
distances and the mean lattice of each configuration pair.

The analysis verifies:

- ACF and POSCAR coordinate agreement.
- Bader electron conservation.
- Nearest-site consistency.
- Transitive mapping across all three configurations.

## Results

The unmatched parent sodium is atom 11.

Parent Mn22 maps to child Mn21 in both extracted
configurations.

| Descriptor | FIM extraction | FLIP extraction |
|---|---:|---:|
| Mn Bader change (e) | -0.139398 | -0.139451 |
| Absolute moment change (muB) | -0.625 | -0.619 |
| Mn displacement (Angstrom) | 0.057282 | 0.057313 |

The maximum ACF/POSCAR coordinate discrepancy is
approximately 7.77e-6 Angstrom.

## Interpretation

The candidate Mn exhibits a substantial local
magnetic response and a decrease in its Bader
electron population.

The assignment is geometrical. It does not establish
a dynamical migration pathway.

Displacements use the mean-cell fractional-coordinate
metric rather than an explicit dynamical trajectory.

Nearest-assignment margins are local diagnostics,
not exhaustive global assignment uncertainty estimates.

## Reproduction

Run analyze_mapping.py with NumPy, pandas, SciPy
and pymatgen installed.

The script reads the adjacent VIII_C1_bader directory
and writes the mapping and summary CSV files.
