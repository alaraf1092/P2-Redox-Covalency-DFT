# Phase VIII-C3: Local MnO6 structural reconstruction

## Method

For each transition-metal site, the six nearest
distinct oxygen atoms are identified using periodic
minimum-image distances.

The dimensionless bond-length distortion is defined as:

D = (1/6) sum_i [ (d_i - d_mean) / d_mean ]^2

The seventh oxygen distance is retained as an
additional coordination-shell diagnostic.

## Candidate MnO6 results

| Quantity | Parent | Na11 FIM | Na11 FLIP |
|---|---:|---:|---:|
| Mean bond (Angstrom) | 2.046517 | 1.948500 | 1.948848 |
| Bond range (Angstrom) | 0.237811 | 0.018632 | 0.018932 |
| Seventh O distance (Angstrom) | 3.494130 | 3.489601 | 3.492649 |

Distortion reduction:

- FIM: 99.318689%.
- FLIP: 99.337732%.

All six parent oxygen ligands remain coordinated
to the mapped Mn site.

Parent ligand indices: 31, 32, 37, 50, 55, 56.

## Oxygen population localization

| Quantity | FIM | FLIP |
|---|---:|---:|
| Six-ligand Bader change (e) | -0.409257 | -0.415122 |
| All oxygen Bader change (e) | -0.650216 | -0.641342 |
| Signed net ligand share (%) | 62.941699 | 64.727088 |

The structural contraction, distortion suppression
and localized ligand population changes support a
site-selective Mn-O reconstruction.

These observations are consistent with suppression
of a Jahn-Teller-like distortion, but do not alone
prove a specific orbital occupation or ligand-hole
configuration.

## Reproduction

Run analyze_octahedra.py after VIII-C2.
