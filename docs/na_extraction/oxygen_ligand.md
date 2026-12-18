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
