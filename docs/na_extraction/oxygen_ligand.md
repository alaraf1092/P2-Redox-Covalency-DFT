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
accompanying change in relaxed geometry. The same conclusion holds for the
total energy difference: the spin-only energy changes (Run1-Run3:
-46.510 meV; Run4-Run2: -57.119 meV) account for most of the fully-relaxed
energy difference (Run1-Run2: -51.632 meV), with geometry relaxation
contributing a smaller residual.

### Caveat

This decomposition was performed for Vac02 only (not yet repeated for
Vac11); the two static calculations use the same k-mesh and ENCUT as the
IV-H.2 relaxations, so energies are directly comparable to the relaxed
endpoints. As before, these are projected local-moment magnitudes rather
than Bader charges, so they report spin polarization, not net charge
transfer; Bader analysis on the existing IV-H.2 CHGCAR/AECCAR files is
pending.
