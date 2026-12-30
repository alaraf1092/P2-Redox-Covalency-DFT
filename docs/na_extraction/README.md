# Na-extraction: validated results checkpoint

**Dataset date:** 24 November 2026. **Repository addition:** 25 November 2026. **Status:** selected structures and sampled vacancy orderings; not a global phase diagram.

Research system: P2-Na$_x$Fe$_{0.5}$Mn$_{0.5}$O$_2$ using 18 formula units (Na$_{12}$, Na$_{11}$, Na$_{10}$).

## Navigation

| Document | Coverage |
|---|---|
| [Methods](methods.md) | DFT parameters, structural and magnetic criteria, site-index mapping |
| [Energetics](energetics.md) | Na11 vacancy ranking; selected-endpoint tie line |
| [Mn-centered redox](mn_redox.md) | Local Mn fingerprints; nine-site PDOS cross-check |
| [Oxygen-ligand response](oxygen_ligand.md) | Mn22 O6 localization and cross-vacancy response |
| [Figures](figures.md) | Figure A–C previews, scientific captions |
| [Reproducibility](reproducibility.md) | Analysis provenance; data boundaries |
| [Limitations and next steps](limitations.md) | Sampling, k-point, magnetic, and bonding questions |

**Key finding:** The selected structures show **three, two, and one Mn$^{3+}$-like centers** at Na12, Na11 Vac11, and Na10 CL-far, respectively. The detailed oxygen p-projection changes are spatially uneven and dependent on vacancy ordering.

**Boundary:** Neither PDOS-integrated electron populations nor local magnetic moments are formal atomic charges. Na11 Vac11 and Na10 CL-far do not form a nested vacancy-removal sequence.

[Curated data](../../05_results/na_extraction/README.md) · [Research figures](../../07_figures/na_extraction/README.md) · [Manuscript draft](../../08_manuscript/na_extraction_results_draft.md)


<!-- PHASE_VIII_B2_C4B_2026_12_START -->
## December 2026 update: Phase VIII

The matched Na12/Na11 Vac11 dataset now includes
relaxed-parent validation, Bader populations,
periodic atom mapping, local octahedral descriptors,
PDOS integration and numerical robustness analysis.

The November checkpoint above is retained for
historical provenance.

- [Phase VIII scientific summary](../../results/phase_VIII/VIII_B2_C4b_summary.md)
- [Reproducibility guide](../../results/phase_VIII/REPRODUCIBILITY.md)
- [Matched Bader analysis](../../results/phase_VIII/VIII_C1_bader/README.md)
- [Local structural analysis](../../results/phase_VIII/VIII_C3_local_structure/README.md)
- [Matched PDOS analysis](../../results/phase_VIII/VIII_C4a_pdos/README.md)
- [PDOS robustness](../../results/phase_VIII/VIII_C4b_pdos_robustness/README.md)
<!-- PHASE_VIII_B2_C4B_2026_12_END -->

<!-- PHASE_VIII_C4C_2026_12_START -->
## Phase VIII-C4c — Occupation validation

The matched Na-extraction analysis now includes
occupation-weighted band projections, integrated
OUTCAR populations and higher-precision XML
reconstruction.

### Site-selective Mn response

Parent Mn22 maps to Mn21 in both extracted structures.

The target Mn site ranks first among the nine Mn
sites for occupation loss and absolute spin reduction
under PDOS, OUTCAR, XML4 and PROCAR analysis.

### Oxygen coordination response

The target oxygen shell comprises parent atom IDs
31, 32, 37, 50, 55 and 56.

| XML4 descriptor | FIM | FLIP |
|---|---:|---:|
| Target Mn d occupation change | −0.029844 | −0.029725 |
| Ligand O-p occupation change | −0.068001 | −0.069633 |
| Per-site ligand enrichment | 2.523 | 2.566 |
| Absolute ligand response fraction | 33.53% | 33.92% |
| Ligands with occupation loss | 6/6 | 6/6 |

O55 exhibits the largest occupied-weight depletion
within the six coordinating ligands in both XML4
extraction comparisons.

### Magnetic configuration sensitivity

The XML4 FLIP-minus-FIM comparison gives a summed
absolute Fe projected-spin change of approximately
16.66 μB and a summed absolute Fe projected occupation
change of approximately 0.0127 electrons.

Approximately 98.49% of the absolute oxygen projected-spin
response occurs outside the target Mn coordination shell.

These results motivate further investigation of the
spatial distinction between extraction-associated
occupation redistribution and magnetic-branch-associated
spin redistribution.

### Supporting data

- [C4c scientific summary](../../results/phase_VIII/VIII_C4c_projection_validation/SCIENTIFIC_SUMMARY.md)
- [Matched site analysis](../../results/phase_VIII/VIII_C4c_projection_validation/C4c3_matched_validation/README.md)
- [XML precision analysis](../../results/phase_VIII/VIII_C4c_projection_validation/C4c4B_xml_precision/README.md)
- [Numerical synthesis](../../results/phase_VIII/VIII_C4c_projection_validation/C4c5_verified_synthesis/package/README.md)
- [Interpretation limits](limitations.md)
<!-- PHASE_VIII_C4C_2026_12_END -->

## Phase VIII-C4d figure archive

Review [the Na layer and vacancy](../../results/phase_VIII/VIII_C4d_figures/panels/M1.pdf) alongside [the matched MnO₆ geometries](../../results/phase_VIII/VIII_C4d_figures/panels/M2.pdf). The dashed ring marks parent Na site 11 projected into the relaxed cell. The Mn22 → Mn21 comparison follows the same six oxygen ligands in both branches. [Captions](../../results/phase_VIII/VIII_C4d_figures/CAPTIONS.md) describe the numbering and spin conventions.
