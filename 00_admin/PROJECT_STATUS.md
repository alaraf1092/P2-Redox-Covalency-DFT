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
