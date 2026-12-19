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

## A3 Bader analysis: charge is unchanged while spin polarization drops (Vac02, IV-H.2)

### Method

Bader charges were computed from the existing IV-H.2 relaxation outputs for
Vac02 FIM_reference and Fe13_Fe16_flip (no new VASP runs, zero SU), using
chgsum.pl AECCAR0 AECCAR2 to build the all-electron reference and
bader CHGCAR -ref CHGCAR_sum. Both runs gave 65 Bader maxima for 65 atoms,
zero vacuum charge, and 536.0000 electrons, matching the POTCAR valence
total exactly.

### Group sums

| Group | q FIM (e) | q flip (e) | dq (e) | sum \|m\| FIM | sum \|m\| flip | d sum \|m\| |
|---|---|---|---|---|---|---|
| Na (11) | 67.44532 | 67.44648 | +0.00117 | - | - | - |
| Fe (9)  | 110.06950 | 110.05736 | -0.01215 | 37.804 | 37.752 | -0.052 |
| Mn (9)  | 100.58160 | 100.58229 | +0.00069 | 30.631 | 30.679 | +0.048 |
| O (36)  | 257.90358 | 257.91387 | +0.01029 | 7.557 | 5.143 | -2.414 |

The largest single-atom charge change anywhere in the cell is -0.00699 e on
Fe13, one of the two flipped sites. Its local moment reverses completely
(+4.19 to -4.20 uB) while its Bader charge moves by seven thousandths of an
electron.

### Responsive versus non-responsive oxygen

The twelve oxygen sites identified in the A1 analysis as responsive
(O32, 33, 34, 35, 37, 38, 48, 50, 51, 52, 53, 56; each neighbouring Fe13 or
Fe16) behave as follows:

| Subset | n | sum dq (e) | sum d\|m\| (uB) |
|---|---|---|---|
| responsive | 12 | +0.01590 | -2.3670 |
| non-responsive | 24 | -0.00562 | -0.0470 |

The moment response separates the two subsets by a factor of about fifty;
the charge response does not separate them at all. Within the responsive
set the sign of dq is mixed (for example O32 -0.00021, O33 +0.00224,
O38 -0.00108, O53 +0.00392), which is the behaviour expected of numerical
scatter rather than of a systematic charge transfer.

### Spin-channel decomposition

Writing N = N_up + N_down and m = N_up - N_down for a Bader basin,

  dN_up   = (dN + dm)/2
  dN_down = (dN - dm)/2

For a typical responsive site (O32: dN = -0.00021 e, dm = -0.202 uB) this
gives dN_up = -0.101 and dN_down = +0.101. About one tenth of an electron
moves between spin channels while the total occupancy of the basin is
unchanged. This is spin-channel redistribution, not oxidation or reduction.

### Interpretation

Fe spin reconfiguration changes the projected oxygen spin polarization by
32% while leaving the oxygen electron population unchanged to within a few
thousandths of an electron per site. Oxygen magnetic response and oxygen
redox are therefore distinct observables in this system, and a change in
projected local moment cannot by itself be read as evidence of ligand
redox activity.

Because no site anywhere in the cell shows a charge change above 0.007 e,
decomposing the charge response into spin and geometry contributions (the
A2 cross-static design applied to charge) is not warranted: there is no
charge response to decompose. The two A2 static runs were therefore left
with LCHARG = False and no further charge-density runs were made.

### Limitations

Bader charge is a partition of the total density, not a formal oxidation
state, and the absence of a Bader charge change does not establish that
TM-O covalency is unchanged: hybridization can be redistributed with the
total basin population held fixed. Spin-resolved PDOS, and if the
projections validate, COHP/ICOHP, are needed for the covalency question.
This analysis covers Vac02 only, at a single Na composition (x = 0.611),
and compares one pair of magnetic configurations; it does not address how
oxygen charge evolves along the Na extraction series, which is the central
question of the redox-inventory study.
