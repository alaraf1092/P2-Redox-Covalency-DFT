# Project Status

Project: P2 Redox Inventory vs Covalency

## Platform

Purdue Anvil HPC

## Completed

- Project directory and Git repository initialized
- Parent 66-atom P2 structure constructed
- VASP PBE+U benchmark calculations completed
- Variable-cell PBE+U+D3 parent relaxation completed
- Matched static calculations completed
- Bader and Mn-O distortion analyses performed
- Controlled Jahn-Teller seeding tests completed
- Run05D and Run06E tight relaxations completed
- Run05E and Run06F final 3x3x2 statics completed
- Final Mn22/24/29 magnetic moments verified
- Symmetry-aware structural comparisons performed
- Verified parent benchmark archive created

## Selected results

Lowest tested matched static solution:
Run03 = -422.66929102 eV/cell

Matched tight relaxation energies:

Run05D = -422.39325923 eV/cell
Run06E = -422.33357056 eV/cell

Energy separation:
59.68867 meV/cell = 3.3160 meV/f.u.

Both tight-relaxed branches retain higher
Mn moments at sites 22, 24 and 29.

## Final static checkpoint

Run05E = -422.40764591 eV/cell

Run06F = -422.34836675 eV/cell

Run06F - Run05E = 0.05927916 eV/cell
(3.293287 meV/f.u.).

Both final static calculations passed electronic
convergence checks and retain higher Mn moments
at Mn22, Mn24 and Mn29.

## Pending

- Additional magnetic configuration sampling
- Orbital and projected DOS analysis
- D3 literature-method verification
- Desodiation and oxygen redox calculations
- Mg, Al, Si and Ti doping comparisons
- P2/O2 stability analysis

## Scientific caution

Run03 is the lowest among configurations tested
under the matched static protocol, not a proven
global ground state.

Distinct metastable minima have not been proven.

## Archive

Verified on 2026-11-12.

File:
parent_p2_benchmark_checkpoint_20261112T164628Z.tar.gz

Location:
05_results/parent_benchmark/archives/


<!-- PHASE_VIII_B2_C4B_2026_12_START -->
## Latest research checkpoint: 2026-12-28

Phase VIII-B2 through C4b is complete for the
selected Na12 parent and Na11 Vac11 magnetic branches.

Completed:

- Converged Na12 FIM ionic relaxation.
- Matched relaxed-parent static reference.
- Computational compatibility audit.
- Matched Bader population analysis.
- Periodic atomic mapping.
- Local MnO6 reconstruction analysis.
- Orbital-resolved PDOS integration.
- Numerical integration robustness analysis.
- Portable C4b reproduction against archived results.

The earlier November benchmark sections above
are retained as historical checkpoints.

### Current next steps

1. VIII-C4c: occupation-weighted PROCAR cross-check.
2. VIII-C4d: publication-quality figures.
3. VIII-D: vacancy-site generality and decomposition.
4. Phase IX: additional covalency validation.

Dopant-dependent stability and P2/O2 stability
remain outstanding research objectives.

See the [Phase VIII summary](../results/phase_VIII/VIII_B2_C4b_summary.md)
and [reproducibility guide](../results/phase_VIII/REPRODUCIBILITY.md).
<!-- PHASE_VIII_B2_C4B_2026_12_END -->

<!-- PHASE_VIII_C4C_2026_12_START -->
## Research checkpoint — 2026-12-28

### Phase VIII-C4c completed

The occupation-weighted projection investigation and
final numerical synthesis have been completed for the
matched Na12 FIM, Na11 Vac11 FIM and Na11 Vac11 FLIP
configurations.

| Stage | Task | Status |
|---|---|---|
| C4c.1 | Projection source audit | Complete |
| C4c.2 | Occupation-weighted PROCAR extraction | Complete |
| C4c.3 | Matched site-resolved comparison | Complete |
| C4c.4A | Integrated OUTCAR validation | Complete |
| C4c.4B | XML projection precision experiment | Complete |
| C4c.5 | Final numerical synthesis | Complete |
| C4c.6 | Reproduction and archive verification | Verified |

### Numerical checkpoint

- 106,080 projection blocks processed.
- 162 matched site-orbital source records.
- 810 consolidated site-level comparison records.
- 90 grouped comparison records.
- Eight byte-identical numerical CSV outputs reproduced.
- Maximum observed reproduction difference of zero.
- Archived periodic atom mapping verified.
- Scientific interpretation limitations recorded.

### Principal conclusions

The selected Mn center consistently exhibits the leading
Mn d-occupation and absolute projected-spin reduction.

The coordinating oxygen shell exhibits enhanced
electronic redistribution in both extraction branches.

The magnetic configurations exhibit substantial
projected spin redistribution alongside relatively
small net occupation differences.

Projection printing precision contributes substantially
to the discrepancies observed in orbital population sums.

### Current research priorities

1. VIII-C4d — Publication-quality research figures.
2. VIII-D — Vacancy-site generality and response decomposition.
3. Phase IX — Additional bond-resolved covalency validation.
4. Dopant-dependent electronic structure and stability.
5. P2/O2 phase stability and structural evolution.

The preceding project checkpoints are retained for
historical provenance.

### Research records

- [Scientific summary](../results/phase_VIII/VIII_C4c_projection_validation/SCIENTIFIC_SUMMARY.md)
- [Reproducibility guide](../results/phase_VIII/VIII_C4c_projection_validation/REPRODUCIBILITY.md)
- [Curation provenance](../results/phase_VIII/VIII_C4c_projection_validation/provenance/CURATION_SUMMARY.json)
- [Validation status](../results/phase_VIII/VIII_C4c_projection_validation/C4c5_verified_synthesis/package/results/C4c5_validation.json)
<!-- PHASE_VIII_C4C_2026_12_END -->

## Phase VIII-C4d figure archive

The [figure archive](../results/phase_VIII/VIII_C4d_figures/README.md) contains five proposed main figures and five supplementary figures. All ten pages reproduced with matching rendered pixels in the assembly environment. Visual review and manuscript placement remain open.

Phase VIII-D will test whether the Vac11 response extends to other vacancy sites.
