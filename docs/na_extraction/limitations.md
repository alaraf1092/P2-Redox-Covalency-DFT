# Outstanding questions and next calculations

**Do not upgrade provisional trends to global ground-state, equilibrium phase or oxygen-redox claims without additional tests.**

1. Finish single-Na-vacancy sampling at parent Na02, Na06, Na07, Na09, Na10 and Na12; Vac08 has a converged relaxation but no 3×3×2 static.
2. Explore alternative magnetic and charge-localization initializations for the low-energy Na11 candidates and reference endpoints.
3. Check k-point sensitivity of the ~1.012 meV/f.u. Vac11–Vac03 splitting and ~7.214 meV/f.u. tie-line excess.
4. Compare additional candidate Na10 and Na12 endpoint states before interpreting composition stability.
5. Consider vibrational/configurational entropy and finite-temperature free energies for equilibrium stability questions.
6. For quantitative bond covalency or oxygen-redox claims, use well-defined additional bonding/electronic descriptors and methodological controls. PDOS projection changes alone do not demonstrate either.
7. Preserve numerical tables, parameter hashes, source paths, job IDs and convergence records in permanent project storage.

**Important trajectory distinction:** Na11 Vac11 and Na10 CL-far are not sequentially nested vacancy-removal states. A nested Na12 → Na11 Vac01 → Na10 CL-far comparison was examined separately; Vac01 is higher in energy than Vac11 in the sampled dense-static set.


<!-- PHASE_VIII_B2_C4B_2026_12_START -->
## Phase VIII update (2026-12-28)

The matched Vac11 analysis has strengthened the
site-selective Mn-centered oxidation interpretation
and the evidence for localized ligand redistribution.

Remaining limitations:

- Bader population changes are not formal oxidation
  states or independent oxygen-redox fractions.
- PAW-projected weights are not complete atomic
  electron populations.
- Independently referenced band-edge windows do not
  establish absolute band alignment.
- Very small net magnetic-branch weight differences
  can be sensitive to numerical integration.
- Relaxed magnetic-branch comparisons alone cannot
  isolate pure magnetic causality.
- Numerical quadrature agreement does not establish
  k-point, basis-set or DFT+U convergence.
- Vac11 results do not establish vacancy-site
  generality or global phase stability.
- Quantitative covalency and ligand-hole claims
  require additional electronic/bonding descriptors.

See the [Phase VIII checkpoint](../../results/phase_VIII/VIII_B2_C4b_summary.md).
<!-- PHASE_VIII_B2_C4B_2026_12_END -->

<!-- PHASE_VIII_C4C_2026_12_START -->
## Phase VIII-C4c numerical and scientific limitations

### Projection precision

The accumulated contribution of individually printed
three-decimal orbital projections introduces substantial
numerical sensitivity in occupation-weighted sums.

Four-decimal XML reconstruction reduces the absolute
total projected-weight discrepancy relative to OUTCAR
by approximately 93–94% compared with PROCAR.

Residual differences remain. Controlled XML rounding
does not reproduce every aspect of the original
projection-output generation process.

### Methodological dependence

PDOS integration, integrated OUTCAR populations,
PROCAR and XML reconstruction share the underlying
PAW electronic states.

Their agreement provides numerical consistency evidence.
Additional electronic structure calculations are required
to establish robustness against functional selection,
Hubbard U parameters, basis-set choices and magnetic
state sampling.

### Electronic population interpretation

- Projected populations are incomplete atomic populations.
- Bader populations do not directly define formal oxidation states.
- Occupation changes cannot directly determine redox fractions.
- Oxygen enrichment describes spatial localization.
- Signed net fractions may be amplified by cancellation.
- Small magnetic-branch occupation changes can change sign.
- Method spreads are numerical sensitivity descriptors.
- Method spreads do not constitute confidence intervals.

### Magnetic response

The magnetic branches contain relaxed structural
differences. Their comparison cannot independently
establish a purely magnetic mechanism.

### Remaining scientific questions

Further validation is required to establish:

- Vacancy-site generality.
- Independent oxygen redox.
- Definitive oxygen ligand-hole formation.
- Quantitative Mn–O covalency changes.
- Dopant-dependent stability.
- Global P2/O2 phase stability.

See the [projection validation summary](../../results/phase_VIII/VIII_C4c_projection_validation/SCIENTIFIC_SUMMARY.md)
and [numerical sensitivity table](../../results/phase_VIII/VIII_C4c_projection_validation/C4c5_verified_synthesis/package/results/C4c5_method_sensitivity.csv).
<!-- PHASE_VIII_C4C_2026_12_END -->
