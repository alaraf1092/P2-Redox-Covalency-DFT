# Site-resolved oxygen-ligand response

Occupied site-projected O p populations were integrated to the Fermi level of each calculation. The 36 physical oxygen sites were tracked by parent-structure indices, using the verified non-Na index shift after Na removal.

The six parent oxygen atoms around Mn22 are **O31, O32, O37, O50, O55, O56**. This coordination shell is preserved as 6/6 nearest oxygen neighbors in Na12, Na11 Vac11 and Na11 Vac01.

## Mn22 O6 response relative to Na12

| Descriptor | Vac11 | Vac01 |
|---|---:|---:|
| Signed Mn22 O6 O p projection change | **-0.077563** | **-0.065479** |
| Negative-response Mn22 oxygen sites | **6/6** | **6/6** |
| Whole-cell signed O p change (36 sites) | -0.110102 | -0.109502 |
| Mn22 O6 share of sum of absolute site changes | **35.80%** | **36.37%** |
| Mean per-site absolute response enrichment vs other 30 O | **2.788×** | **2.858×** |

The six Mn22 O atoms are **16.7% of the oxygen sites** but contribute ~36% of the sum of absolute O-site projected population changes. This is a *spatial-response concentration* metric, **not** a fraction of redox charge.

For Vac11 the vacancy-nearest six O sites overlap the parent Mn22 shell at 2 of 6 sites; for Vac01 the nearest shell overlap is 0 of 6. The robust Mn22-shell response thus cannot be explained solely by membership among the nearest six O atoms to the vacancy, although longer-range relaxation and electrostatic effects remain possible.

## Different vacancy ordering, different local response

The complete 36-site Vac11 and Vac01 difference vectors (relative to the same parent) have **Pearson r = +0.62722**, with matching change signs at **23/36** sites. The whole-cell projected O p populations are almost equal (124.014355 and 124.014955 respectively), but the **sum of absolute sitewise differences** is **0.158823** projected electrons.

For example parent O55 shows -0.018656 (Vac11) versus -0.005315 (Vac01). The Mn30 O6 signed change is +0.025685 (Vac11) compared with +0.000973 (Vac01), even as Mn30 remains Mn3+-like at Na11 in both arrangements.

Because the mean response integrates differently for each geometry, these differences indicate vacancy-sensitive *projected orbital redistribution*, not experimentally resolved charge transfer or oxygen oxidation.

## Scientific limitations

- Atomic/orbital projections depend on the VASP representation and are not formal Bader charges, quantitative oxygen holes or a stand-alone covalency measure.
- Each structure is referenced to its own Fermi energy; composition-to-composition DOS traces do not provide absolute band-edge offsets.
- The parent and two Na11 vacancy arrangements are different relaxed geometries.
- Some individual site-sign differences are small; magnitude and numerical convergence matter.

[Figure C](figures.md) · [Curated summary CSV](../../05_results/na_extraction/oxygen_response_summary.csv)

---

## Spin-configuration response of oxygen (IV-H.2, Vac02 and Vac11)

**Indexing note:** the section above uses parent (Na12) atom indices. Everything below uses the Na11 (x = 0.611) cell: Na 1-11, Fe 12-20, Mn 21-29, O 30-65.

Setting: ENCUT 900 eV, Gamma 5x5x4, ISIF = 3 relaxation, EDIFFG -0.01 eV/A, PBE+U+D3. Each vacancy (Vac02, Vac11) was relaxed in two magnetic states: FIM (all Fe up, all Mn down) and a double flip (Fe13 and Fe16 reversed).

### Observation

Summed |site-projected moment| of the 36 O sites drops by 31.9 % on flipping (Vac02: 7.557 -> 5.143 muB; Vac11: 7.579 -> 5.161 muB); the fixed-geometry statics gave the same effect (7.557 -> 5.140), so it is not an artefact of relaxation. The same 12 O sites carry ~98 % of the reduction in all three determinations: O32, O33, O34, O35, O37, O38, O48, O50, O51, O52, O53, O56.

### Selection rule

Every one of the 12 responsive O has Fe13 or Fe16 as a nearest TM neighbour (6 with Fe13, 6 with Fe16, none shared). No non-responsive O has a flipped Fe neighbour (drop < 0.01 muB). Per-site data: `05_results/na_extraction/oxygen_site_response_IVH2.csv`.

### Interpretation

The numbers fit linear superposition of neighbour spins: a responsive O (Fe up + Fe flipped + Mn down) falls from ~0.25 to ~0.05 muB (drop ~0.20), consistent with ~+0.09 muB per Fe neighbour and ~+0.05 muB per Mn neighbour; 12 x 0.20 = 2.4 muB equals the total reduction (2.414 muB). This indicates nearest-neighbour spin cancellation. A reduced O moment is **not** by itself a reduction of covalency.

Magnetic reconfiguration substantially modifies oxygen spin polarization without an apparent change in the formal Mn redox inventory. Whether charge also redistributes (Fe-O / Mn-O) is not established by moments and requires Bader / PDOS analysis (pending).

### Mn redox inventory (two independent probes)

Mn28 and Mn29 are Mn3+, Mn21-27 are Mn4+, identically in all four runs:

- Site moments: |m| ~ 3.90 muB (Mn3+) vs ~3.27 muB (Mn4+).
- Jahn-Teller geometry: Mn3+ shows two elongated Mn-O bonds (~2.15-2.20 A), mean Mn-O 2.043-2.049 A, spread 0.24-0.28 A; Mn4+ mean 1.946-1.950 A, spread <= 0.07 A.

### Limitations

- FIM and flip energies/moments come from different relaxed geometries; the magnetic vs structural contributions are separated by the planned 2x2 cross-calculation (A2).
- Site projections depend on the VASP projection sphere and are not Bader charges.

## A2 cross-static decomposition: isolating spin from geometry (Vac02, IV-H.2)

### Motivation

The oxygen spin-response result above (Run1 vs Run2, fully relaxed FIM and
flip configurations) changes both the Fe spin configuration and the relaxed
geometry simultaneously. A reviewer could argue the 31.9% drop in summed
|m(O)| reflects the geometry change rather than the spin reconfiguration
itself, since FIM_relaxed and flip_relaxed are two different optimized
structures.

To isolate the two effects, two single-point static calculations (IBRION=-1,
NSW=0, same ENCUT/KPOINTS/ISMEAR as the IV-H.2 relaxations) were run:

- Run3 (FIMgeom_flipspin): POSCAR = Run1 CONTCAR (FIM-relaxed geometry,
  unchanged), MAGMOM = Run2 INCAR values (flip spin state: Fe13, Fe16 set to
  -4.2, all other Fe +4.2).
- Run4 (flipgeom_FIMspin): POSCAR = Run2 CONTCAR (flip-relaxed geometry,
  unchanged), MAGMOM = Run1 INCAR values (FIM spin state: all Fe +4.2).

Both jobs converged in 28 electronic steps with no ionic relaxation, so the
atomic positions are identical to their source CONTCAR in every case.

### Results

| Run | Geometry | Spin | Total energy (eV) | Total moment (uB) | sum \|m(O)\| (uB) |
|---|---|---|---|---|---|
| Run1 (relaxed) | FIM | FIM | -418.89429907 | 16 | 7.557 |
| Run3 (static)  | FIM | flip | -418.94080932 | -4.0000001 | 5.137 |
| Run2 (relaxed) | flip | flip | -418.94593116 | -4 | 5.143 |
| Run4 (static)  | flip | FIM | -418.88881224 | 15.9999967 | 7.555 |

Fe13 and Fe16 moments confirm the intended spin state in both static runs
(Run3: Fe13 = -4.201, Fe16 = -4.205, all other Fe +4.18 to +4.21; Run4: all
Fe12-20 +4.19 to +4.21, no flipped sites).

### Interpretation

Holding geometry fixed at the FIM-relaxed structure and only flipping the
spin label reproduces essentially the same oxygen-moment drop as the full
relaxation comparison:

- Geometry fixed, spin flipped (Run1 -> Run3): 7.557 -> 5.137 (-32.0%)
- Full relaxation (Run1 -> Run2): 7.557 -> 5.143 (-31.9%)

The two numbers agree to within 0.1 percentage points. Reversing the test
(flip-relaxed geometry, FIM spin imposed, Run4) restores sum |m(O)| to 7.555,
matching Run1 almost exactly, again with the geometry held fixed at the
flip-relaxed structure.

This 2x2 cross design shows that the oxygen spin-polarization change is
attributable to the Fe spin reconfiguration itself, not to the small
accompanying change in relaxed geometry.

### Factorial decomposition

Writing M = sum_i |m(O_i)| and taking the two spin contrasts and the two
geometry contrasts separately:

| Contrast | dM (uB) | dE (meV) | Effect |
|---|---|---|---|
| Run3 - Run1 | -2.420 | -46.510 | spin, at FIM geometry |
| Run2 - Run4 | -2.412 | -57.119 | spin, at flip geometry |
| Run4 - Run1 | -0.002 | +5.487 | geometry, at FIM spin |
| Run2 - Run3 | +0.006 | -5.122 | geometry, at flip spin |
| Run2 - Run1 | -2.414 | -51.632 | fully relaxed (both) |

Averaged effects and the difference-in-differences interaction term:

- Spin:        dM = -2.416 uB,  dE = -51.815 meV
- Geometry:    dM = +0.002 uB,  dE = +0.182 meV
- Interaction: dM = +0.008 uB,  dE = -10.609 meV

The oxygen moment response is overwhelmingly spin-dominated: the averaged
geometry effect and the spin-geometry interaction are both at the level of
numerical precision for this quantity and should not be quoted as resolved
physical effects.

The energy decomposition behaves differently. The spin term dominates
(-51.8 meV), the averaged geometry term is negligible (+0.18 meV), but the
spin-geometry interaction (-10.6 meV, about 20% of the total relaxed
difference) is not negligible: geometry relaxation stabilizes the flip
branch more than the FIM branch. The correct statement is therefore that
spin reconfiguration provides the dominant energetic stabilization, while
structural relaxation contributes mainly through its coupling to the spin
state rather than as an independent additive term.

### Caveat

This decomposition was performed for Vac02 only (not yet repeated for
Vac11); the two static calculations use the same k-mesh and ENCUT as the
IV-H.2 relaxations, so energies are directly comparable to the relaxed
endpoints. As before, these are projected local-moment magnitudes rather
than Bader charges, so they report spin polarization, not net charge
transfer; Bader analysis on the existing IV-H.2 CHGCAR/AECCAR files is
pending.

## A3 Bader analysis: oxygen spin polarization versus basin electron population (Vac02, IV-H.2)

Revision note: this section replaces the first version (commit b29f977). That
version combined Bader electron populations with VASP projected moments
(RWIGS-sphere values from the OUTCAR magnetization table) in a spin-channel
decomposition. The two quantities come from different spatial partitions, so
that decomposition was not valid. All spin quantities below are integrated
over the same Bader basins as the charge. The first version also described
the small charge changes as numerical scatter; the analysis below shows a
small but resolved net charge response.

### Method

- Charge: bader CHGCAR -ref CHGCAR_sum, where CHGCAR_sum = AECCAR0 + AECCAR2.
  Run with both the default on-grid method (with automatic refinement) and
  the weight method (-b weight), on the same 180 x 180 x 224 grid.
- Spin: the magnetization block of the ISPIN = 2 CHGCAR was extracted to
  CHGCAR_mag and integrated over the charge-defined basins
  (bader -vac off CHGCAR_mag -ref CHGCAR_sum).
- No new VASP calculations (zero SU). Inputs are the IV-H.2 Vac02
  FIM_reference and Fe13_Fe16_flip relaxation outputs.

### Checks

- 65 Bader maxima for 65 atoms, zero vacuum charge, 536.0000 electrons in
  both runs and both methods.
- Basin-integrated magnetization sums to +16.0000 uB (FIM) and -4.0000 uB
  (flip), equal to the OUTCAR total moments.
- Fe13 and Fe16 Bader moments: +4.202 / +4.206 uB (FIM), -4.192 / -4.197 uB
  (flip).

### Internal scale: Bader signature of one formal redox step

In the FIM cell, the Jahn-Teller-distorted Mn3+ sites (Mn28, Mn29) and the
Mn4+ sites (Mn21-27) give:

| Method | mean N(Mn4+) | spread Mn4+ | mean N(Mn3+) | N(Mn3+) - N(Mn4+) |
|---|---|---|---|---|
| default | 11.14534 | 0.00675 | 11.28210 | +0.13676 |
| weight  | 11.15016 | 0.00825 | 11.28768 | +0.13752 |

The Mn3+ assignment of Mn28 and Mn29 rests on two independent probes: larger
local moments (about 3.90 versus 3.27 uB) and Jahn-Teller-elongated MnO6
octahedra (mean Mn-O 2.04-2.05 A with two long bonds), against near-regular
Mn4+ octahedra (mean Mn-O 1.95 A). The contrast of about 0.14 e is used as an
internal reference scale for redox-associated Bader population differences
in this calculation. It is calibrated on Mn and is not a detection threshold
for oxygen-centred redox; the Bader signature of a ligand-hole state may
differ.

### Method sensitivity

Across all 65 atoms, the difference in dN (flip - FIM) between the default
and weight methods is at most 0.00117 e (rms 0.00033 e); for oxygen, at
most 0.00092 e (rms 0.00031 e). This bounds algorithmic sensitivity on a
fixed grid only. Grid refinement has not been performed.

### Results

Summed oxygen moments:

| Partition | FIM (uB) | flip (uB) | change |
|---|---|---|---|
| Bader basin, sum abs m(O) | 8.4443 | 5.3705 | -36.4% |
| Projected (RWIGS), sum abs m(O) | 7.557 | 5.143 | -31.9% |

The Bader basins capture more oxygen moment than the projection spheres;
the relative drop is larger, not smaller, under the Bader partition.

Oxygen subsets (default method, dN = N_flip - N_FIM):

| Subset | n | sum dN (e) | mean dN (e) | MAE (e) | RMS (e) | max abs dN (e) | sum dm_Bader (uB) |
|---|---|---|---|---|---|---|---|
| responsive | 12 | +0.01590 | +0.00133 | 0.00176 | 0.00216 | 0.00392 | -3.0034 |
| non-responsive | 24 | -0.00562 | -0.00023 | 0.00051 | 0.00079 | 0.00209 | -0.0704 |

The correlation between dN and signed dm_Bader depends on how the sites are
grouped:

| Set | n | Pearson r |
|---|---|---|
| all oxygen | 36 | -0.48 |
| responsive | 12 | +0.81 |
| non-responsive | 24 | +0.92 |

Within each subset, sites with a larger moment loss gain less population or
lose population. The negative value over all 36 sites arises because the
responsive subset combines a large moment loss with a small positive mean
population change; it reflects the contrast between subsets, not a common
site-level trend. Neighbouring oxygens respond to the same Fe perturbation
and are not independent observations, so no significance test is attached.

Same-basin spin-channel decomposition (dN_up = (dN + dm)/2,
dN_down = (dN - dm)/2, both from Bader basins): at the twelve responsive
sites dN_up ranges from -0.110 to -0.139 e and dN_down from +0.114 to
+0.138 e. Per-site values are in
05_results/na_extraction/A3_bader_charge_vs_moment_Vac02.csv.

Group sums (default method): Fe -0.01215 e, O +0.01029 e, Na +0.00117 e,
Mn +0.00069 e. The largest single-atom change is -0.00699 e on Fe13.

A secondary group of six oxygen sites (O30, O31, O36, O49, O54, O55) shows a
small coherent response (dm_Bader -0.009 to -0.010 uB, dN -0.0007 to
-0.0021 e), while the remaining eighteen non-responsive sites change by
less than 0.0012 uB. Its structural origin has not been assigned.

### Interpretation

Between the two relaxed magnetic configurations, integration of the
magnetization density over the charge-defined Bader basins shows a
redistribution of 0.11-0.14 e between spin channels at each of the twelve
responsive oxygen sites, while the net basin population at those sites
changes by at most 0.004 e, about 32 times smaller. The A2 cross-static
calculations attribute the oxygen moment change predominantly to the
magnetic configuration rather than to the accompanying relaxation; the
Bader quantities here are taken from the relaxed endpoints and are not
themselves decomposed into spin and geometry contributions.

For scale, 0.004 e is under 3% of the Mn3+/Mn4+ Bader population contrast in
the same cell (0.137 e).

A small but nonzero net population response is obtained on the present
grid. Responsive oxygens gain on average +0.0013 e per site. Their mean
absolute change (0.0018 e) is about six times the fixed-grid method
sensitivity for oxygen (rms 0.0003 e), and the sign agrees between the two
Bader methods at ten of the twelve sites. Differential grid convergence has
not been tested.

The site-level relation between population and moment changes is not a
single trend: it is positive within each subset and negative only when the
subsets are pooled (see Results). It is reported descriptively.

At the cell level, the population changes are dominated by a decrease on Fe
(-0.012 e) and an increase on O (+0.010 e), consistent with a small Fe-O
charge redistribution spread over many sites and below one tenth of the
Mn3+/Mn4+ contrast.

Oxygen spin polarization and net oxygen basin population are therefore
strongly decoupled in magnitude, although a residual association remains.
Changes in oxygen moments, whether projected or Bader-integrated, are
insufficient on their own to establish oxygen-centred redox activity.

### Limitations

- Grid convergence of the differential Bader populations has not been
  established; only fixed-grid method sensitivity has been assessed.
- The two magnetic configurations were independently relaxed, so the
  population differences may contain both magnetic and structural
  contributions. The A2 cross-static calculations were run without
  charge-density output, so cancellation between spin-induced and
  geometry-induced population changes cannot be excluded. A separate
  decomposition was not prioritized given the small combined differences.
- Bader populations are not formal oxidation states. Small population
  changes do not establish that TM-O hybridization or ligand-hole character
  is unchanged; spin-resolved PDOS and validated bonding descriptors are
  required for that question.
- The Mn3+/Mn4+ Bader contrast is an internal reference scale, not a
  quantitative threshold for oxygen-centred redox.
- Correlations are descriptive; oxygen sites are not independent
  observations.
- Vac02 only, at a single Na composition (x = 0.611). This is a
  fixed-composition control for the redox-inventory study and does not by
  itself determine how charge compensation is distributed during
  desodiation.
