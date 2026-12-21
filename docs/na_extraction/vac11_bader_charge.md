# Vac11 Bader charge-population comparison

## Scope

Fixed-composition comparison of the independently relaxed Vac11
FIM_reference and Fe13_Fe16_flip states from phase IV-H.2.
The analysis was performed on Anvil as Slurm job 22874708.

The differences below are defined as double flip minus FIM. They describe
electron populations integrated in Bader basins.

## Method and inputs

- Bader version 1.05, default grid-based method with automatic refinement.
- `bader CHGCAR -ref CHGCAR_sum`, with
  `CHGCAR_sum = AECCAR0 + AECCAR2`.
- Each state's densities came from its corresponding Vac11 IV-H.2
  relaxation directory.
- Density grid for both states: 180 x 180 x 224.
- This analysis integrated charge density. Bader-integrated spin
  populations for Vac11 are not reported here.

## Checks

- Slurm job 22874708 completed with exit code 0:0.
- Both calculations reported 65 significant Bader maxima, 536.0000
  electrons and vacuum charge 0.0000.
- Each ACF.dat contains 65 atom indices.
- Maximum periodic ACF-to-CHGCAR coordinate distance was
  7.946956366570059e-07 A for FIM and
  7.041025356873128e-07 A for the double flip.
- Species order matches between states. All 65 FIM sites have the
  same-index atom as their nearest same-element site in the flip state,
  using the FIM lattice for the comparison.
- The largest same-index distance under that comparison was
  0.008204186285431708 A. The minimum nearest-to-second-nearest margin
  was 2.555601275051491 A. This geometric check supports the mapping.

## Results

| Element | Number of sites | Sum of population differences (e) |
|---|---:|---:|
| Na | 11 | +0.001198 |
| Fe | 9 | -0.009909 |
| Mn | 9 | +0.000008 |
| O | 36 | +0.008707 |

The sum of the displayed element differences is +0.000004 e. Both ACF
footers report 536.0000 electrons; the residual is consistent with the
precision of the printed per-site populations.

The largest absolute oxygen change is O33, +0.003036 e. Fe13 and Fe16
change by -0.005759 e and -0.005312 e, respectively. Site indices follow
the Na11 ordering: Na 1-11, Fe 12-20, Mn 21-29 and O 30-65.

The complete site-level values are in
[Vac11_bader_charge_difference.csv](../../05_results/na_extraction/Vac11_bader_charge_difference.csv).

## Context and limitations

For the documented Vac02 default-method analysis, the summed Fe and O
changes are -0.01215 e and +0.01029 e, respectively. Vac02 and Vac11
therefore show changes in the same direction at the element-sum level.

The calculations compare independently relaxed magnetic endpoints.
Consequently, the population differences can include both magnetic and
structural contributions. A site-by-site comparison across different
vacancies requires separate verification of physical atom correspondence.

Differential grid convergence and fixed-grid method sensitivity for
Vac11 have not been established. Bader populations are partition-dependent
and are not formal oxidation states. These charge results alone do not
establish oxygen-centred redox or ligand-hole character.

For the Vac02 charge and spin analysis, see
[oxygen_ligand.md](oxygen_ligand.md).
