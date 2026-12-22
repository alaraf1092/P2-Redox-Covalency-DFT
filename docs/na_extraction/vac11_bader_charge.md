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

## Spin, method and grid checks

This section extends the charge comparison above and supersedes any statement there that spin, method or grid sensitivity is untested. All differences are Fe13_Fe16_flip minus FIM_reference. The 12 responsive oxygens (O32-35, O37, O38, O48, O50-53, O56) are the sites identified in the earlier projected-moment analysis.

### Runs

| Check | Job | Type |
|---|---|---|
| Spin in charge-defined basins | 22882001 | post-processing |
| Default vs weight partitioning, 180x180x224 | 22884299 | post-processing |
| Matched static densities, 180x180x224 and 216x216x270 | 22887902-22887905 | VASP static |
| Charge and spin Bader on the four static densities | 22904323 | post-processing |

Within each grid pair only NGXF, NGYF and NGZF differ. Every density gives 65 Bader maxima, 536.00000 electrons and total moments of +16.000 (FIM) or -4.000 (flip) muB.

### Responsive oxygens (12 sites)

| Density and method | Mean dN (e) | Max abs dN (e) |
|---|---|---|
| Relaxation density, default | +0.00095 | 0.0030 |
| Relaxation density, weight | +0.00103 | 0.0027 |
| Static 180x180x224, default | +0.00097 | 0.0030 |
| Static 216x216x270, default | +0.00099 | 0.0035 |

| Sensitivity of site-level dN, responsive oxygens | rms (e) | Max (e) |
|---|---|---|
| Method (weight - default) | 0.00048 | 0.00099 |
| Grid (fine - baseline) | 0.00063 | 0.00110 |

The Bader moment change is grid-stable: site-level differences are at most 0.00024 muB. The mean change is -0.250 muB per responsive site, and the summed absolute oxygen moment falls by 36.29% (baseline) and 36.31% (fine grid). The 12 largest moment changes are the same 12 sites on both grids.

### Group sums of dN (e per cell)

| Group | 180x180x224 | 216x216x270 |
|---|---|---|
| Fe | -0.01031 | -0.01097 |
| O | +0.00894 | +0.00887 |
| Na | +0.00113 | +0.00168 |
| Mn | +0.00024 | +0.00042 |

The Mn3+/Mn4+ population contrast (Mn28 and Mn29 minus the other seven Mn, FIM) is 0.135 e on the baseline grid and 0.136 e on the fine grid.

### Energy

The flip minus FIM energy is -48.916 meV per cell on the baseline grid and -48.915 meV on the fine grid. The two states have different relaxed geometries, so this is not a fixed-geometry spin-flip energy.

### What is supported

- The net population change at each responsive oxygen stays below 0.004 e, under 3% of the internal Mn3+/Mn4+ contrast, while about 0.12-0.14 e shifts between spin channels.
- The mean change of about +0.001 e per responsive oxygen is reproduced by both partitioning methods and both grids.
- Individual site dN values are uncertain by up to about 0.001 e. O37 changes sign between grids, and O32 falls from +0.00106 to +0.00007 e between methods. Signs and rankings of single sites, and site-level correlations between dN and dm, should not be interpreted.

### Limits

- Two grids bound the sensitivity; they do not establish an asymptotic limit.
- The grid test covers Vac11 only.
- The weight method was applied to charge only, on the baseline grid.
- The two states were relaxed independently, so spin and geometry contributions to dN are not separated.
- Bader populations are partition-dependent and are not formal oxidation states. These results do not by themselves establish or exclude oxygen redox or a change in metal-oxygen covalency.
