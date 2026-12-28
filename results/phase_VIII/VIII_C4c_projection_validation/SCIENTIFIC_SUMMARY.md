# Scientific summary | Phase VIII-C4c

## 1. Scope and numerical design

The analysis compares a relaxed Na12 ferrimagnetic parent
with two Na11 Vac11 magnetic branches using previously
generated VASP electronic structure calculations.

Electronic populations were examined through complementary
representations of the same PAW electronic states.

- Trapezoidal integration of orbital-resolved PDOS.
- Simpson integration of orbital-resolved PDOS.
- Integrated OUTCAR orbital populations.
- Occupation-weighted PROCAR projections.
- Four-decimal XML orbital projections.
- Controlled three-decimal reduction of XML projections.

The controlled rounding analysis uses identical band
occupations and k-point weights for both XML precision levels.

## 2. Site-selective Mn response

Parent Mn22 maps to Mn21 in both Na11 configurations.

Changes are calculated as extracted configuration minus parent.

| Method | FIM Δd occupation | FLIP Δd occupation |
|---|---:|---:|
| PDOS trapezoidal | −0.029925 | −0.029744 |
| PDOS Simpson | −0.029735 | −0.029028 |
| OUTCAR | −0.030000 | −0.030000 |
| XML4 | −0.029844 | −0.029725 |
| XML3 | −0.021980 | −0.016250 |
| PROCAR | −0.021910 | −0.017350 |

The target Mn site ranks first among nine Mn sites for
both projected d-occupation loss and absolute spin loss
under PDOS, OUTCAR, XML4 and PROCAR analysis.

Earlier real-space Bader analysis identified target Mn
electron population changes of approximately −0.1394 e
for both extraction branches.

Together with local octahedral reconstruction, these
results support a site-selective Mn-centered oxidation
signature for the selected vacancy configuration.

Projected population changes do not directly measure
formal oxidation-state changes.

## 3. Oxygen-ligand electronic redistribution

The coordinating oxygen shell contains parent atom IDs
31, 32, 37, 50, 55 and 56.

| Method | FIM ligand Δp | FLIP ligand Δp |
|---|---:|---:|
| PDOS trapezoidal | −0.068446 | −0.070569 |
| PDOS Simpson | −0.068334 | −0.070247 |
| OUTCAR | −0.067000 | −0.068000 |
| XML4 | −0.068001 | −0.069633 |
| XML3 | −0.064370 | −0.052460 |
| PROCAR | −0.064630 | −0.054140 |

All six coordinating oxygen atoms exhibit reduced
occupied O-p weight under PDOS, OUTCAR, XML4 and PROCAR
analysis in both extraction branches.

### XML4 spatial localization

| Descriptor | FIM | FLIP |
|---|---:|---:|
| Coordinating oxygen sites | 6 | 6 |
| Total oxygen sites | 36 | 36 |
| Absolute response fraction | 33.53% | 33.92% |
| Per-site enrichment | 2.523 | 2.566 |
| Top-six response overlap | 4/6 | 4/6 |
| Strongest responding shell ligand | O55 | O55 |

The absolute response fraction is the sum of the
absolute ligand occupation changes divided by the
corresponding sum over all oxygen sites.

Per-site enrichment compares the mean absolute response
of the six ligands with the mean absolute response of
the remaining thirty oxygen atoms.

The six ligands represent 16.67% of oxygen sites.
Their enhanced response supports localized ligand
electronic redistribution around the responding Mn center.

Signed net depletion fractions are sensitive to
cancellation between positive and negative changes.
They cannot establish an oxygen-redox fraction.

## 4. Magnetic-branch redistribution

The following comparison is calculated as Na11 FLIP
minus Na11 FIM.

| XML4 group | Net ΔN | Sum of absolute ΔN | Sum of absolute ΔM |
|---|---:|---:|---:|
| Target Mn d | +0.000119 | 0.000119 | 0.005053 |
| Other Mn d | +0.004316 | 0.004316 | 0.021278 |
| Fe d | +0.001409 | 0.012659 | 16.661497 |
| Ligand O p | −0.001632 | 0.002522 | 0.034638 |
| Other O p | +0.004275 | 0.011153 | 2.258187 |
| All O p | +0.002643 | 0.013675 | 2.292825 |

The Fe response is dominated by two spin-reversed sites.

Approximately 98.49% of the summed absolute oxygen
projected-spin response occurs outside the target
Mn coordination shell.

This spatial distribution differs from the enhanced
ligand occupation response associated with sodium
extraction.

The comparison supports a separation between projected
spin redistribution and net occupied-weight changes.
The relaxed magnetic branches also contain structural
differences, limiting purely magnetic causal attribution.

## 5. Projection precision sensitivity

| Configuration | OUTCAR | XML4 | XML3 | PROCAR |
|---|---:|---:|---:|---:|
| Na12 FIM | 467.439 | 467.032226 | 459.629890 | 461.015590 |
| Na11 FIM | 461.545 | 461.146870 | 454.445590 | 455.696700 |
| Na11 FLIP | 461.582 | 461.194502 | 454.628120 | 455.854160 |

The table reports summed projected weight.

Using four-decimal XML projections reduces the absolute
total-weight discrepancy relative to OUTCAR by
approximately 93–94% compared with actual PROCAR output.

Controlled three-decimal rounding of XML projections
reintroduces substantial accumulated underestimation.

This experiment identifies projection printing precision
as a major source of numerical sensitivity.

Residual discrepancies remain between controlled XML3
and actual PROCAR values. The experiment does not
attribute every discrepancy exclusively to rounding.

## 6. Recommended interpretation

PDOS integration, integrated OUTCAR populations and
four-decimal XML reconstruction provide complementary
checks on the target Mn and coordinating oxygen response.

The direction of several small magnetic-branch occupation
changes depends on numerical representation.

Three-decimal projection sums should be interpreted
cautiously when resolving small population differences.

## 7. Scientific limitations

- The analysis addresses one selected Na vacancy.
- Magnetic configurations do not exhaust all possible states.
- PAW occupation projections are incomplete atomic populations.
- The projection methods share underlying DFT calculations.
- Numerical agreement does not establish functional or U convergence.
- Formal charge partitioning remains method-dependent.
- Independent oxygen redox requires additional evidence.
- Quantitative covalency requires bond-resolved descriptors.
- Vacancy generality, dopant effects and P2/O2 stability remain open.

## 8. Numerical evidence

- [Mn rankings](C4c5_verified_synthesis/package/results/C4c5_Mn_ranking.csv)
- [Oxygen localization](C4c5_verified_synthesis/package/results/C4c5_oxygen_localization.csv)
- [Method sensitivity](C4c5_verified_synthesis/package/results/C4c5_method_sensitivity.csv)
- [Magnetic branches](C4c5_verified_synthesis/package/results/C4c5_magnetic_branch.csv)
- [Projection precision](C4c5_verified_synthesis/package/results/C4c5_projection_precision.csv)
- [Site-level changes](C4c5_verified_synthesis/package/results/C4c5_site_changes.csv)
