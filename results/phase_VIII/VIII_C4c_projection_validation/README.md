# Phase VIII-C4c | Occupation and projection validation

## Research objective

This analysis examines the numerical robustness of the
Na-extraction response in P2-NaₓFe₀.₅Mn₀.₅O₂ using
orbital-resolved electronic occupations and projected spin.

The comparison uses an 18-formula-unit parent cell and
two magnetic configurations of the selected Vac11
single-vacancy structure.

| Configuration | Composition | Na content |
|---|---|---:|
| Na12 FIM | Na12Fe9Mn9O36 | 0.6667 |
| Na11 Vac11 FIM | Na11Fe9Mn9O36 | 0.6111 |
| Na11 Vac11 FLIP | Na11Fe9Mn9O36 | 0.6111 |

## Principal findings

- Parent Mn22 exhibits the largest projected d-occupation
  loss and absolute projected-spin reduction among nine Mn sites.
- All six coordinating oxygen ligands exhibit reduced
  occupied O-p weight in both extraction branches.
- Four-decimal XML projections recover approximately
  2.52-fold and 2.57-fold ligand response enrichment.
- Magnetic-branch comparisons exhibit large Fe and O
  projected-spin changes alongside small occupied-weight changes.
- Controlled projection rounding demonstrates substantial
  sensitivity to finite output precision.

## Analysis workflow

| Stage | Description |
|---|---|
| [C4c.2](C4c2_procar_occupations/README.md) | Occupation-weighted PROCAR extraction |
| [C4c.3](C4c3_matched_validation/README.md) | Matched site-resolved comparison |
| [C4c.4A](C4c4A_outcar_precision/README.md) | Integrated OUTCAR validation |
| [C4c.4B](C4c4B_xml_precision/README.md) | XML reconstruction and rounding experiment |
| [C4c.5–6](C4c5_verified_synthesis/package/README.md) | Verified numerical synthesis |

## Research documentation

- [Scientific summary](SCIENTIFIC_SUMMARY.md)
- [Reproducibility guide](REPRODUCIBILITY.md)
- [Scientific limitations](C4c5_verified_synthesis/package/results/SCIENTIFIC_LIMITATIONS.md)
- [Reproduction status](C4c5_verified_synthesis/package/REPRODUCTION_STATUS.json)
- [Curation provenance](provenance/CURATION_SUMMARY.json)

## Previous research checkpoint

- [Phase VIII-B2 through C4b](../VIII_B2_C4b_summary.md)
- [Periodic atomic mapping](../VIII_C2_atomic_mapping/README.md)
- [Local structural reconstruction](../VIII_C3_local_structure/README.md)

## Interpretation boundary

The combined evidence supports site-selective Mn-centered
oxidation accompanied by localized oxygen-ligand electronic
redistribution within the selected Vac11 configurations.

Independent oxygen redox, definitive ligand holes and a
quantitative Mn–O covalency mechanism remain unconfirmed.
